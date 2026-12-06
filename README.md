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

## Installing Custom Maps (359 Maps Pre-Loaded Out of the Box)
- **All 21 stock CoD4 maps + 338 custom maps** have individual per-map waypoint scripts (`waypoints/<mapname>_waypoints.gsc`) built directly into `z_bw_mac.iwd`—they load automatically on demand with **zero compilation or setup required**.
- To install any custom map, create the `usermaps` folder if it does not exist yet and place the map's `.ff` and `.iwd` files inside its own subfolder:
  ```text
  ~/Library/Application Support/Call of Duty 4/usermaps/<mapname>/
  ```
  *(Example: `~/Library/Application Support/Call of Duty 4/usermaps/mp_fav/mp_fav.ff`)*
- Load custom maps in-game via console (`~`):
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
   - `set bots_manage_fill 12` — Auto-fill lobby to 12 players (you + 11 bots)
   - `set bots_skill 0` — Mixed bot difficulties (`1`–`7` for Easy to Veteran, `9` for fully randomized stats)
   - `set bots_main_debug 1` — Toggle 3D waypoint debug overlay (`0` to hide)
