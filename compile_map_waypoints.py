#!/usr/bin/env python3
import os, sys, zipfile, shutil

if len(sys.argv) < 2:
    print("Usage: python3 compile_map_waypoints.py <mapname> [mapname2 ...]")
    print("Example: python3 compile_map_waypoints.py mp_4t4scrap mp_rust")
    sys.exit(1)

home = os.path.expanduser("~")
mod_dir = f"{home}/Library/Application Support/Call of Duty 4/Mods/BotWarfare"
iwd_path = f"{mod_dir}/z_bw_mac.iwd"
tmp_dir = "/tmp/z_bw_mac_build"

if os.path.exists(tmp_dir):
    shutil.rmtree(tmp_dir)
with zipfile.ZipFile(iwd_path) as z:
    z.extractall(tmp_dir)

custom_gsc = f"{tmp_dir}/maps/mp/bots/waypoints/_custom_map.gsc"
txt = open(custom_gsc, errors="ignore").read()

added = []
for m in sys.argv[1:]:
    m = m.strip().lower()
    csv_path = f"{tmp_dir}/scriptdata/waypoints/{m}_wp.csv"
    if not os.path.exists(csv_path):
        print(f"Skipping {m}: {m}_wp.csv not found in scriptdata/waypoints/")
        continue
    if f'mapname == "{m}"' in txt:
        print(f"{m} is already compiled in _custom_map.gsc")
        continue
    lines = [l.strip() for l in open(csv_path, errors="ignore") if l.strip()]
    count = int(lines[0])
    wp_lines = lines[1:count+1]
    fn = [f"\nwp_{m}()", "{", "\twaypoints = [];"]
    for idx, row in enumerate(wp_lines):
        toks = row.split(",")
        org = toks[0].strip().split()
        if len(org) < 3:
            continue
        fn.append(f"\twaypoints[ {idx} ] = spawnstruct();")
        fn.append(f"\twaypoints[ {idx} ].origin = ( {org[0]}, {org[1]}, {org[2]} );")
        wtype = toks[2].strip() if len(toks) > 2 and toks[2].strip() else "stand"
        fn.append(f'\twaypoints[ {idx} ].type = "{wtype}";')
        fn.append(f"\twaypoints[ {idx} ].children = [];")
        if len(toks) > 1 and toks[1].strip():
            for ci, ch in enumerate(toks[1].strip().split()):
                fn.append(f"\twaypoints[ {idx} ].children[ {ci} ] = {ch};")
        if len(toks) > 3 and toks[3].strip():
            ang = toks[3].strip().split()
            if len(ang) >= 3:
                fn.append(f"\twaypoints[ {idx} ].angles = ( {ang[0]}, {ang[1]}, {ang[2]} );")
    fn.append("\treturn waypoints;\n}\n")
    txt = txt.replace("main( mapname )\n{", f'main( mapname )\n{{\n\tif ( mapname == "{m}" ) level.waypoints = wp_{m}();', 1)
    txt += "\n".join(fn)
    added.append(m)

if added:
    open(custom_gsc, "w").write(txt)
    os.remove(iwd_path)
    os.system(f'cd "{tmp_dir}" && zip -r -X -q "{iwd_path}" maps scripts scriptdata -x "*.DS_Store"')
    print("Compiled custom map waypoints into z_bw_mac.iwd:", added)

shutil.rmtree(tmp_dir)
