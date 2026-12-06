# IW3 Bot Warfare — Native macOS Port

Native macOS port of **Bot Warfare** (`ineedbots/iw3_bot_warfare`) for **Call of Duty 4: Modern Warfare** on Mac **without CoD4x or Wine**.

## Requirements
- **64-bit Mac Compatibility Converter (Yash Singh's converter / `COD4MPCompat`)**: Required to run the 32-bit `COD4MP.image` engine binary natively on Apple Silicon / modern 64-bit macOS via Rosetta 2. Set up the converter first before installing this mod.

## Manual Installation (Drag & Drop)

1. **Unzip & Install the Mod Folder**:
   - Double-click **`Mods.zip`** to extract the `Mods` folder.
   - Copy `Mods/BotWarfare` into:
     ```text
     ~/Library/Application Support/Call of Duty 4/Mods/BotWarfare
     ```
2. **Replace `COD4MP.image`**:
   - Open Finder and go to:
     ```text
     ~/Library/Application Support/Steam/steamapps/common/Call of Duty 4/Call of Duty 4.app/Contents/Call of Duty 4 Multiplayer.app/Contents/SharedSupport/
     ```
   - Back up your existing `COD4MP.image`, then drag the patched `COD4MP.image` from this release into `SharedSupport/` to replace it.
   - *Note:* `COD4MP.image` keeps `getXuid()` intact so unmodded CoD4 and `sv_pure 1` servers continue to work normally.

## Installing Custom Maps & Compiling Waypoints
1. **Place Custom Map Files (`.ff` and `.iwd`)**:
   Create the `usermaps` folder if it does not exist yet, then place each custom map's files inside its own subfolder:
   ```text
   ~/Library/Application Support/Call of Duty 4/usermaps/<mapname>/
   ```
   *(Example: `~/Library/Application Support/Call of Duty 4/usermaps/mp_fav/mp_fav.ff`)*
2. **Activate Waypoints for Custom Maps (Up to 6 Custom Maps at a Time)**:
   - All **21 stock CoD4 maps** plus `mp_4nuketown`, `mp_4d_office`, and `mp_4hanoi` work immediately out of the box.
   - All **360** `*_wp.csv` waypoint files from Bot Warfare are bundled inside `z_bw_mac.iwd` (`scriptdata/waypoints/`). Because CoD4's 32-bit script VM has a strict memory ceiling (compiling more than ~6–8 extra maps at once will freeze the game on load), run `compile_map_waypoints.py` with the **up to 6 custom maps** you want active alongside the 21 stock maps:
     ```bash
     python3 compile_map_waypoints.py mp_fav mp_highrise mp_skidrow
     ```
   - To list all **360** available map names inside `z_bw_mac.iwd`:
     ```bash
     python3 -c 'import os, zipfile; z=zipfile.ZipFile(os.path.expanduser("~/Library/Application Support/Call of Duty 4/Mods/BotWarfare/z_bw_mac.iwd")); print("\n".join(sorted(n.split("/")[-1][:-7] for n in z.namelist() if n.endswith("_wp.csv"))))'
     ```
3. **Load Custom Maps In-Game**:
   Open the console (`~`) and run:
   ```text
   map mp_fav
   ```

## Customizing Bot Names (`botnames.txt`)
Edit `botnames.txt` (up to 40 names, max 15 characters each, letters/digits/`_`/`-` only) and re-apply to `COD4MP.image`:
```bash
python3 bw_patch_image.py COD4MP.image apply ./bak botnames.txt
```
Then copy the updated `COD4MP.image` back into `SharedSupport/`.

## How to Play & Controls
1. Launch **Call of Duty 4 Multiplayer** using your 64-bit Mac compatibility converter setup.
2. Open **Mods** on the main menu, select **BotWarfare**, and click **Launch**.
3. Start a private/LAN match and press **Frag + Smoke** (or **Middle Mouse + 4**) to open the **Bot Warfare** menu, or configure via console (`~`):
   - `set bots_manage_add 1-12` - Adds 1 to 12 bots
   - `set bots_manage_fill 1-12` — Auto-fill lobby to 1-12 players (you + 11 bots)
   - `set bots_skill 0` — Mixed bot difficulties (`1`–`7` for Easy to Veteran, `9` for fully randomized stats)
   - `set bots_main_debug 1` — Toggle 3D waypoint debug overlay (`0` to hide)
 
   ## To open up Bot Warfare, here are the controls
   
     Open the menu or go back: `G+4`

     Confirm: `V`

     Scroll left or right and up and down: `Use your trackpad`
