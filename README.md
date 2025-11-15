# Bounty of One Save Editor

A save file editor for [Bounty of One](https://steamcommunity.com/app/1968730) that allows you to decrypt, modify, and re-encrypt save files.

## Game Information

- **Game**: Bounty of One
- **Steam**: https://steamcommunity.com/app/1968730
- **Default Save Location** (Windows): `C:\Users\<USERNAME>\AppData\LocalLow\OptizOnion\BountyOfOne\<STEAMID>\gamedata.sav`

## Features

- Decrypt encrypted save files using XOR encryption
- Convert save data to human-readable INI format
- Modify game values (integers, floats, strings)
- Re-encrypt modified saves back to game format
- Preserves key order and data types

## Requirements

- Python 3.6+
- No external dependencies (uses only standard library)

## Usage

### Unpacking a Save File

Convert an encrypted save file to an editable INI file:

```bash
./unpack_save.py gamedata.sav
```

This creates `gamedata.ini` with sections `[ints]`, `[floats]`, and `[strings]`.

Options:
- `-o <output>` - Specify output INI file path
- `-k <key>` - Use custom XOR key (default: `cheh`)

### Editing the Save

Open the generated `.ini` file in any text editor and modify values:

```ini
[ints]
gold=9999
level=100

[floats]
health=999.0

[strings]
player_name=YourName
```

### Packing a Save File

Convert the edited INI back to an encrypted save file:

```bash
./pack_save.py gamedata.ini
```

This creates `gamedata.sav` ready to use in the game.

Options:
- `-o <output>` - Specify output save file path
- `-k <key>` - Use custom XOR key (default: `cheh`)

## File Format

The save files use:
- XOR encryption with repeating key `cheh`
- JSON structure with three sections: `ints`, `floats`, `strings`
- Each section contains parallel `keys` and `values` arrays

## Example Workflow

```bash
# 1. Backup your original save
cp gamedata.sav gamedata.sav.backup

# 2. Unpack the save
./unpack_save.py gamedata.sav

# 3. Edit gamedata.ini with your favorite editor
nano gamedata.ini

# 4. Pack it back
./pack_save.py gamedata.ini -o gamedata.sav

# 5. Launch the game and enjoy!
```

## License

MIT License

Copyright (c) 2025

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## Disclaimer

This tool is for educational purposes. Always backup your save files before editing. Use at your own risk.