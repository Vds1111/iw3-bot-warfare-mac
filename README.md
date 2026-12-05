# IW3 Bot Warfare — Native macOS Port

Native macOS port of **Bot Warfare** (`ineedbots/iw3_bot_warfare`) for **Call of Duty 4: Modern Warfare** on Mac **without CoD4x or Wine**.

## Requirements
- **64-bit Mac Compatibility Converter (`COD4MPCompat` / Lego Mac Compat)**: Required to run the 32-bit `COD4MP.image` engine binary natively on Apple Silicon / modern 64-bit macOS via Rosetta 2. Set up the converter first before installing this mod.

## Manual Installation (Drag & Drop)

1. **Install the Mod Folder**:
   Copy `Mods/BotWarfare` into:
   ```text
   ~/Library/Application Support/Call of Duty 4/Mods/BotWarfare
   ```
2. **Replace `COD4MP.image`**:
   - Open Finder and go to:
     ```text
     ~/Library/Application Support/Steam/steamapps/common/Call of Duty 4/Call of Duty 4.app/Contents/Call of Duty 4 Multiplayer.app/Contents/SharedSupport/
     ```
   - Back up your existing `COD4MP.image`, then drag the patched `COD4MP.image` from this release into `SharedSupport/` to replace it.

## Waypoints & Custom Maps
- **Pre-Compiled Out of the Box**: All 20 stock CoD4 maps plus `mp_4nuketown`, `mp_4d_office`, and `mp_4hanoi` work immediately with zero setup.
- **All 360 Custom Map Waypoints Included**: All 360 `*_wp.csv` waypoint files from Bot Warfare are bundled inside `z_bw_mac.iwd` (`scriptdata/waypoints/`). Because CoD4's 32-bit script pool crashes if all 360 maps are compiled simultaneously, run the included helper script whenever you want to enable additional custom maps:
  ```bash
  python3 compile_map_waypoints.py mp_4t4scrap mp_rust
  ```

## How to Play
1. Launch **Call of Duty 4 Multiplayer** using your 64-bit Mac compatibility converter setup.
2. Open **Mods** on the main menu, select **BotWarfare**, and click **Launch**.
3. Start a private/LAN match and open the **Bot Warfare** menu (or use the console `~` with `set bots_skill 0` for mixed skills, `1`–`7` for Easy to Veteran, or `9` for fully randomized bot stats).
