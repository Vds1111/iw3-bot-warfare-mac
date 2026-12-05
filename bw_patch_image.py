#!/usr/bin/env python3
# bw_patch_image.py -- apply / re-apply the bot-input patch and custom bot names to COD4MP.image
#
#   python3 bw_patch_image.py COD4MP.image apply   backup_folder  botnames.txt
#   python3 bw_patch_image.py COD4MP.image status  backup_folder
#   python3 bw_patch_image.py COD4MP.image restore backup_folder
#
# Works on an original image OR on one that already has the SV_BotUserMove/bwset patch
# (e.g. your release image): the names can be changed as often as you like by editing
# botnames.txt and running apply again. The first run keeps COD4MP.image.orig in backup_folder
# if the image is still original.
import sys
if len(sys.argv) < 4:
    print(__doc__ if __doc__ else open(__file__).read().split("import sys")[0])
    sys.exit(1)
import os, shutil, struct, sys

img, mode, bakdir = sys.argv[1], sys.argv[2], sys.argv[3]
namesfile = sys.argv[4] if len(sys.argv) > 4 else ""
SIZE = 6092520
BOTMOVE_VA, BOTMOVE_LEN = 0x1c1f30, 0x220
BWSET_VA, BWSET_LEN = 0x147fb0, 0x80
TABLE_ENTRY_VA = 0x40c804                       # method table entry for getxuid
SITE_VA, SITE_RET = 0x1c17e4, 0x1c17f0          # inside SV_AddTestClient
SITE_ORIG = bytes.fromhex("89542408c744240414f63700")
FMT_VA = 0x37f614                               # connect string used for bot clients
CAVE_VA = 0x1c1fa0                              # spare bytes after the rewritten SV_BotUserMove
BOTMOVE_HEX = "5589e5535683ec108b750883be8412020000744a89f02d8cc4ee01c1f80269c045b5154389c3891c24e83253ffff8b80e80000008886740e0200a184c4ee018986600e02008b4610488946088d86600e020089442404893424e8c2aeffff83c4105e5b5dc3"
BWSET_HEX = "5589e5535683ec100fb75d0883fb40734b69f334560a0081c68cc4ee0183be84120200007436c7042400000000e84e6906008886760e0200c7042401000000e83c6906008886770e0200c7042402000000e82a6906008986640e020083c4105e5b5dc3"
ORIG = os.path.join(bakdir, "COD4MP.image.orig")
os.makedirs(bakdir, exist_ok=True)

def fo(va): return va - 0x1000

def fail(msg):
    print("ERROR:", msg); sys.exit(1)

data = bytearray(open(img, "rb").read())
if len(data) != SIZE: fail("COD4MP.image has an unexpected size (%d); not the build this patch was made for" % len(data))
if struct.unpack_from("<I", data, 0)[0] != 0xfeedface: fail("not an i386 Mach-O")

bm_code = bytes.fromhex(BOTMOVE_HEX)
assert BOTMOVE_VA + len(bm_code) <= CAVE_VA
bm_full = bm_code.ljust(BOTMOVE_LEN, b"\xcc")
bs = bytes.fromhex(BWSET_HEX).ljust(BWSET_LEN, b"\xcc")
cur_bm = bytes(data[fo(BOTMOVE_VA):fo(BOTMOVE_VA) + BOTMOVE_LEN])
cur_bs = bytes(data[fo(BWSET_VA):fo(BWSET_VA) + BWSET_LEN])
nameptr, handler, flag = struct.unpack_from("<3I", data, fo(TABLE_ENTRY_VA))
name_off = fo(nameptr)
cur_name = bytes(data[name_off:name_off + 8])

core_patched = (cur_bm[:len(bm_code)] == bm_code and cur_bs == bs and cur_name.startswith(b"bwset\0"))
core_original = (cur_bm[:9] == bytes.fromhex("5589e581ec88000000")
                 and bytes(data[fo(0x1c2150):fo(0x1c2150) + 6]) == bytes.fromhex("5589e583ec18")
                 and cur_bs[:3] == bytes.fromhex("5589e5")
                 and handler == BWSET_VA and cur_name == b"getxuid\0")

site = bytes(data[fo(SITE_VA):fo(SITE_VA) + 12])
site_orig = (site == SITE_ORIG)
site_patched = (site[0] == 0xe9 and site[5:] == b"\x90" * 7
                and SITE_VA + 5 + struct.unpack_from("<i", site, 1)[0] == CAVE_VA)
fmt_off = fo(FMT_VA)
fmt = bytes(data[fmt_off:data.index(b"\0", fmt_off)])

def names_state():
    if site_patched and b"\\name\\%s" in fmt:
        # N is the imm32 of 'mov ecx, N' in the stub
        n = struct.unpack_from("<I", data, fo(CAVE_VA) + 5)[0]
        return "custom bot names (%d)" % n
    if site_orig and b"bot%d" in fmt: return "default (bot0, bot1, ...)"
    return "UNKNOWN"

def load_names(path):
    names = []
    for line in open(path, encoding="utf-8", errors="ignore"):
        n = line.strip()
        if not n: continue
        if len(n) > 15 or not n.isascii() or not all(c.isalnum() or c in "_-" for c in n):
            fail("bad bot name %r: use at most 15 letters/digits/_/- and no spaces" % n)
        if n not in names: names.append(n)
    if not 1 <= len(names) <= 40: fail("botnames.txt needs between 1 and 40 names")
    return names

def build_cave(names):
    n = len(names)
    table_va = (CAVE_VA + 35 + 3) & ~3
    ptrs, blob, va = [], bytearray(), table_va + 4 * n
    for nm in names:
        ptrs.append(va)
        b = nm.encode() + b"\0"
        blob += b
        va += len(b)
    if va > BOTMOVE_VA + BOTMOVE_LEN: fail("too many/too long names for the spare space")
    stub = (b"\x89\xd0"                                  # mov eax, edx        (edx = bot counter)
            b"\x31\xd2"                                  # xor edx, edx
            b"\xb9" + struct.pack("<I", n) +             # mov ecx, N
            b"\xf7\xf1"                                  # div ecx             (edx = counter % N)
            b"\x8b\x04\x95" + struct.pack("<I", table_va) +   # mov eax, [edx*4 + table]
            b"\x89\x44\x24\x08"                          # mov [esp+8], eax    (name pointer -> %s)
            b"\xc7\x44\x24\x04" + struct.pack("<I", FMT_VA))  # mov [esp+4], fmt
    stub += b"\xe9" + struct.pack("<i", SITE_RET - (CAVE_VA + len(stub) + 5))
    assert len(stub) == 35
    cave = stub.ljust(table_va - CAVE_VA, b"\xcc") + b"".join(struct.pack("<I", p) for p in ptrs) + bytes(blob)
    return cave

if mode == "status":
    print("core patch   :", "PATCHED" if core_patched else "original" if core_original else "UNKNOWN (partially patched or different build)")
    print("bot names    :", names_state())
    print("orig backup  :", "present" if os.path.exists(ORIG) else "none yet")
    sys.exit(0)

if mode == "apply":
    if not core_patched and not core_original:
        fail("image doesn't match the expected bytes; refusing to patch. Run restore, or send the report to Claude.")
    names = load_names(namesfile) if namesfile else None
    if names is not None:
        if not (site_orig or site_patched):
            fail("SV_AddTestClient doesn't match the expected bytes; not patching names")
        if b"\\name\\bot%d" not in fmt and b"\\name\\%s" not in fmt:
            fail("unexpected bot connect string, send this to Claude: %r" % fmt)
        if b"bot%d" in fmt and b"%" in fmt.split(b"bot%d")[0]:
            fail("bot name is not the first conversion in the connect string, send this to Claude: %r" % fmt)
        refs = bytes(data[:0x407000]).count(struct.pack("<I", FMT_VA))
        if refs != 1:
            fail("the bot connect string is referenced %d times (expected 1); not patching names" % refs)
    if not os.path.exists(ORIG):
        if core_original and (names is None or (site_orig and b"bot%d" in fmt)):
            shutil.copy2(img, ORIG)
            print("backed up original image to", ORIG)
        elif core_patched:
            print("note: this image was already patched, so there is no original to back up (that's fine, only the names are being updated)")
        else:
            print("warning: image is only partly patched and no backup exists; keep your own copy")
    with open(img, "r+b") as f:
        if core_original:
            f.seek(fo(BOTMOVE_VA)); f.write(bm_full)
            f.seek(fo(BWSET_VA)); f.write(bs)
            f.seek(name_off); f.write(b"bwset\0\0\0")
            print("core patched: SV_BotUserMove rewritten, getXuid() is now bwset()")
        else:
            print("core patch already present")
        if names is not None:
            cave = build_cave(names)
            f.seek(fo(CAVE_VA)); f.write(cave)
            if b"bot%d" in fmt:
                new = fmt.replace(b"bot%d", b"%s")
                f.seek(fmt_off); f.write(new + b"\0" * (len(fmt) + 1 - len(new)))
            f.seek(fo(SITE_VA))
            f.write(b"\xe9" + struct.pack("<i", CAVE_VA - (SITE_VA + 5)) + b"\x90" * 7)
            print("bot names patched:", ", ".join(names))
    chk = open(img, "rb").read()
    assert chk[fo(BOTMOVE_VA):fo(BOTMOVE_VA) + len(bm_code)] == bm_code
    assert chk[fo(BWSET_VA):fo(BWSET_VA) + BWSET_LEN] == bs
    print("done: %s is patched and ready to use" % img)
    sys.exit(0)

if mode == "restore":
    if not os.path.exists(ORIG): fail("no original backup found in " + bakdir)
    if os.path.getsize(ORIG) != SIZE: fail("backup has the wrong size")
    shutil.copy2(ORIG, img)
    print("image restored from backup")
    sys.exit(0)
