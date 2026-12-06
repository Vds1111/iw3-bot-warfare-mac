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

## Installing Custom Maps & Waypoints
1. **Place Custom Map Files (`.ff` and `.iwd`)**:
   Put each custom map's files inside its own folder under `usermaps`:   
   ```text
   ~/Library/Application Support/Call of Duty 4/usermaps/<mapname>/
   ```
   *(Example: `~/Library/Application Support/Call of Duty 4/usermaps/mp_rust/mp_rust.ff`)*
 
    (Create usermaps folder if you haven't already)

3. **Enable Waypoints for That Map**:
   - All 20 stock CoD4 maps plus `mp_4nuketown`, `mp_4d_office`, and `mp_4hanoi` work out of the box.
   - All **360** `*_wp.csv` waypoint files from Bot Warfare are already bundled inside `z_bw_mac.iwd` (`scriptdata/waypoints/`). To enable waypoints for any additional custom map without hitting CoD4's script memory limit, run:
     ```bash
     python3 compile_map_waypoints.py mp_rust
     ```

## How to Play
1. Launch **Call of Duty 4 Multiplayer** using your 64-bit Mac compatibility converter setup.
2. Open **Mods** on the main menu, select **BotWarfare**, and click **Launch**.
3. Start a private/LAN match (or load a custom map via console `map mp_rust`) and open the **Bot Warfare** menu (or use `set bots_skill 0` for mixed skills, `1`–`7` for Easy to Veteran, or `9` for fully randomized bot stats).

## Controls
Open Bot Warfare Menu or go back `G+4`

Confirm `V`

Scrolling `Using trackpad`

### Changing the bot names

`GET THE botnames.txt FROM /Mods/BotWarfare/ScriptData`

The names are stored inside `COD4MP.image`, so editing a file in the game folder does nothing by itself. You re-patch the image and reinstall it.

1. Put these three files together in one folder, for example `~/Downloads`:
   - `bw_patch_image.py`
   - `botnames.txt` (one name per line, up to 15 letters/digits/`_`/`-`, no spaces, up to 40 names)
   - a copy of the image:
  

   ```bash
   cp "$HOME/Library/Application Support/Steam/steamapps/common/Call of Duty 4/Call of Duty 4.app/Contents/Call of Duty 4 Multiplayer.app/Contents/SharedSupport/COD4MP.image" ~/Downloads/COD4MP.image
   ```

2. Edit `~/Downloads/botnames.txt`, then run:

   ```bash
   cd ~/Downloads
   python3 bw_patch_image.py COD4MP.image apply ./bak botnames.txt
   ```

3. Quit CoD4, then replace the game's image with the patched one (Finder: right-click
   `Call of Duty 4 Multiplayer.app` → Show Package Contents → Contents → SharedSupport,
   then drag the new `COD4MP.image` in and choose Replace). The full path is:

   `~/Library/Application Support/Steam/steamapps/common/Call of Duty 4/Call of Duty 4.app/Contents/Call of Duty 4 Multiplayer.app/Contents/SharedSupport/COD4MP.image`

Bots take names from the list in order. If you add more bots than names, the list starts over.
