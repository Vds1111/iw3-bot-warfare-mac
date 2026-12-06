#!/usr/bin/env python3
import os, sys, zipfile, shutil

if len(sys.argv) < 2:
    print("Usage: python3 compile_map_waypoints.py <map1> [map2 ...] (up to 6 custom maps at a time)")
    sys.exit(1)

targets = [m.strip().lower() for m in sys.argv[1:7]]
home = os.path.expanduser("~")
mod_dir = f"{home}/Library/Application Support/Call of Duty 4/Mods/BotWarfare"
iwd_path = f"{mod_dir}/z_bw_mac.iwd"
tmp_dir = "/tmp/z_bw_mac_build"

if os.path.exists(tmp_dir):
    shutil.rmtree(tmp_dir)
with zipfile.ZipFile(iwd_path) as z:
    z.extractall(tmp_dir)

wp_dir = f"{tmp_dir}/scriptdata/waypoints"
avail = {f[:-7]: f for f in os.listdir(wp_dir) if f.endswith("_wp.csv")}
aliases = {
    "mp_mw2_subbase_night": "mp_sbase",
    "mp_mw2_rust_night": "mp_mw2_rust",
    "mp_mw2_quarry_night": "mp_mw2_quarry",
    "mp_mw2_underpass_night": "mp_mw2_underpass",
    "mp_mw3_hardhat_night": "mp_mw3_hardhat",
    "mp_seatown_snow": "mp_seatown",
}

stock_maps = [
    "mp_backlot", "mp_bloc", "mp_bog", "mp_broadcast", "mp_carentan",
    "mp_cargoship", "mp_citystreets", "mp_convoy", "mp_countdown", "mp_crash",
    "mp_crash_snow", "mp_creek", "mp_crossfire", "mp_farm", "mp_killhouse",
    "mp_overgrown", "mp_pipeline", "mp_shipment", "mp_showdown", "mp_strike", "mp_vacant",
]

custom_gsc = f"{tmp_dir}/maps/mp/bots/waypoints/_custom_map.gsc"
old_txt = open(custom_gsc, errors="ignore").read()
dtc_start = old_txt.index("doTheCheck_()")
dtc_end = old_txt.index("}", dtc_start) + 1
dtc_block = old_txt[dtc_start:dtc_end]

lines = ["main( mapname )", "{", "\tm = tolower( mapname );"]
fns = []
compiled_custom = []

for m in sorted(set(stock_maps + targets)):
    base = aliases.get(m, m)
    if base not in avail:
        print(f"Skipping {m}: no waypoint CSV found")
        continue
    raw = [l.strip() for l in open(os.path.join(wp_dir, avail[base]), errors="ignore") if l.strip()]
    cnt = int(raw[0])
    lines.append(f'\tif ( m == "{m}" ) level.waypoints = wp_{m}();')
    fn = [f"\nwp_{m}()", "{", "\twps = [];"]
    for idx, row in enumerate(raw[1:cnt+1]):
        toks = [t.strip() for t in row.split(",")]
        org = toks[0].split()
        if len(org) < 3:
            continue
        fn.append(f"\twps[{idx}] = spawnstruct();")
        fn.append(f"\twps[{idx}].origin = ({org[0]},{org[1]},{org[2]});")
        wtype = toks[2] if len(toks) > 2 and toks[2] else "stand"
        fn.append(f'\twps[{idx}].type = "{wtype}";')
        fn.append(f"\twps[{idx}].children = [];")
        if len(toks) > 1 and toks[1]:
            for ci, ch in enumerate(toks[1].split()):
                fn.append(f"\twps[{idx}].children[{ci}] = {ch};")
        if len(toks) > 3 and toks[3]:
            ang = toks[3].split()
            if len(ang) >= 3:
                fn.append(f"\twps[{idx}].angles = ({ang[0]},{ang[1]},{ang[2]});")
    fn.append("\treturn wps;\n}")
    fns.extend(fn)
    if m not in stock_maps:
        compiled_custom.append(m)

lines.append("}\n")
open(custom_gsc, "w").write("\n".join(lines) + dtc_block + "\n" + "\n".join(fns) + "\n")
os.remove(iwd_path)
os.system(f'cd "{tmp_dir}" && zip -r -X -q "{iwd_path}" maps scripts scriptdata -x "*.DS_Store"')
shutil.rmtree(tmp_dir)
print("Compiled stock maps + active custom maps (safe memory limit):", compiled_custom)
