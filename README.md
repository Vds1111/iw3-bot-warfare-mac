# IW3 Bot Warfare — Native macOS Port

Native macOS port of **Bot Warfare** (`ineedbots/iw3_bot_warfare`) for **Call of Duty 4: Modern Warfare** on Mac **without CoD4x or Wine**.

## Requirements
- **64-bit Mac Compatibility Converter (`COD4MPCompat` / Lego Mac Compat)**: Required to run the 32-bit `COD4MP.image` engine binary natively on Apple Silicon / modern 64-bit macOS via Rosetta 2. Set up the converter first before installing this mod. https://github.com/Yash-Singh1/32-bit-ports/releases/tag/cod4-converter-v0.0.0-dev.3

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

## How to Play
1. Launch **Call of Duty 4 Multiplayer** using your 64-bit Mac compatibility converter setup.
2. Open **Mods** on the main menu, select **BotWarfare**, and click **Launch**.
3. Start a private/LAN match and open the **Bot Warfare** menu (or use the console `~` with `/set bots_manage_add 1-10` and `set bots_skill 0`–`7`).
