# Soulseek playlist downloader - setup (Windows and Linux)

This folder is a complete copy of my playlist downloader scripts (built around sldl 2.6.0 for .NET 6), adopted for windows & linux. No credentials are included, you need your own Soulseek account creds.
Tested on macOS only. The Windows and Linux steps below are untested.

## What it does
- **sldl** downloads from Soulseek: a playlist saved in .csv format as possible from https://www.chosic.com/spotify-playlist-analyzer/, or a single track, or an album.
- **renumzeropad.py** runs after downloads. When all tracks of a CSV playlist have arrived, it moves them into a folder named after the CSV and renumbers them in playlist order.
- **Nicotine+** is an optional normal Soulseek client for searching by hand. It cannot read playlist CSVs.

## Dependencies
Required (64-bit versions):
1. **Soulseek account** (a separate account from any other Soulseek client is recommended).
2. **.NET 6 runtime** from dotnet.microsoft.com. Pick ".NET Runtime 6.0.x", not the SDK.
   .NET 6 is out of support but should still be downloadable. A newer runtime (8 or later) may work too:
   see the comments in `dl.bat` / `dl.sh`. Not tested.
3. **Python 3**. On Windows: python.org, with "Add python.exe to PATH" ticked. On Linux it is usually preinstalled.
   The script uses only the standard library, so there is nothing to pip install.


Optional:
- Nicotine+ (nicotine-plus.org).
- yt-dlp + ffmpeg: only for additionally processing YouTube links. Not needed for CSV/search downloads as far as this config shows.
  Windows: `winget install yt-dlp.yt-dlp` and `winget install Gyan.FFmpeg`. Linux: your package manager.

Do NOT swap in the newest sldl from its GitHub repo page: the project was renamed "sockseek" (v3.x) and now runs with a different
config format, my config will not work with it I think.

## Setup: Windows
1. Copy the entire contents of this folder (including the `runtimes` folder) to `C:\Tools\sldl\`.
2. Add `C:\Tools\sldl` to PATH (Start > "environment variables" > Path > New). Reopen the terminal.
3. Edit `sldl.conf`: username, password, and `path` (your download folder).
4. Edit `renumzeropad.py`: `download_folder` (the SAME folder as `path`). Use forward slashes in both files.
5. Create a folder named `csv_to_be_processed` inside the download folder.
6. Test: `dl "some artist - some song"`

If you use a different install folder, also change the script path in the `on-complete` line of `sldl.conf`.
Ignore `dl.sh` on Windows.

## Setup: Linux
1. Install the .NET 6 runtime (x64 or arm64, matching your CPU). It may no longer be in your distro's repositories.
   Microsoft's `dotnet-install` script can install a specific runtime version (see Microsoft's docs for the flags).
2. Copy this folder to e.g. `~/tools/sldl` and run `chmod +x ~/tools/sldl/dl.sh`.
3. Make the command available as `dl`: `ln -s ~/tools/sldl/dl.sh ~/.local/bin/dl`
   (make sure `~/.local/bin` is in your PATH).
4. Edit `sldl.conf`:
   - username, password, and `path` (e.g. `/home/NAME/Music/sldl`)
   - in the `on-complete` line, change `python` to `python3` and set the script path, e.g.
     `on-complete= 1:s: python3 "/home/NAME/tools/sldl/renumzeropad.py" "{path}"`
5. Edit `renumzeropad.py`: `download_folder` (the SAME folder as `path`).
6. Create a folder named `csv_to_be_processed` inside the download folder.
7. Test: `dl "some artist - some song"`
Ignore `dl.bat` on Linux.

## Usage (both systems)
Playlist CSV (export from https://www.chosic.com/spotify-playlist-analyzer/):
1. Put exactly ONE csv in `csv_to_be_processed` (the script takes the first CSV it finds).
   Keep the filename simple: letters and numbers, no special characters.
2. `dl "C:/Users/YOU/Music/sldl/csv_to_be_processed/myplaylist.csv"`
   (Linux: `dl "/home/YOU/Music/sldl/csv_to_be_processed/myplaylist.csv"`)
3. When finished, files end up in a folder named `myplaylist`. Remove the CSV before the next playlist.

Single track or album:
- `dl "artist - title"`
- `dl "Richard Hawley - Coles Corner" -a`   (-a = album)
- `dl --profile flac "Richard Hawley - Coles Corner" -a`   (prefers FLAC/WAV, strict)

Use double quotes around anything with spaces. `dl --help` lists all options.

## Known behavior
- If some tracks of a playlist are not found on Soulseek, the script keeps printing "waiting on completion"
  and leaves the files in the download folder. Move them by hand.
- Track numbers in the filenames are shifted down by one (e.g. 002 becomes 001). This is copied from the original script.





## What is in this folder

The folder is a copy of a working [sldl](https://github.com/fiso64/sldl) 2.6.0 build for .NET 6, plus a few small files for configuration and post-processing. Keep the folder together: the program loads its libraries from the same directory.

### Files you edit or use

| File | Purpose |
|---|---|
| `sldl.conf` | sldl settings: Soulseek login, download folder, format preferences, and a `[flac]` profile. Fill in your own login and paths. |
| `renumzeropad.py` | Python script that sldl runs after downloads. When every track of a CSV playlist has arrived, it moves the files into a folder named after the CSV and renumbers them. Set `download_folder` to the same folder as `path` in `sldl.conf`. |
| `dl.bat` | Windows wrapper that runs `dotnet sldl.dll` with the `sldl.conf` next to it. Use `dl ...` wherever the sldl docs say `sldl ...`. |
| `dl.sh` | The same wrapper for Linux. Run `chmod +x dl.sh` once. |
| `README.md` | Setup and usage instructions. |

### Program files

| File | Purpose |
|---|---|
| `sldl.dll` | The sldl program itself. |
| `sldl.runtimeconfig.json` | Tells .NET which runtime the program needs (.NET 6). |
| `sldl.deps.json` | Lists every library the program depends on. All DLLs below appear in it. |
| `runtimes/win/lib/net6.0/System.Management.dll` | Windows-specific version of a system library, needed by the Google login code. Leave the `runtimes` folder in place. |

### Libraries

These are third-party open-source libraries, not extra files. Downloads from a CSV file or a search string only need some of them. The rest support other input types and stay unused until those are run. Keep the whole folder together.

**Libraries sldl uses directly**

| File | What it is | Used for |
|---|---|---|
| `Soulseek.dll` | Soulseek network client library | All searching and downloading |
| `SmallestCSVParser.dll` | CSV parser | CSV playlist input |
| `TagLibSharp.dll` | Audio file tag library | Reading tags and audio properties (duration, bitrate, sample rate, bit depth) of local files, for `name-format` values and for checking files against conditions |
| `Goblinfactory.Konsole.dll` | Terminal display library | Console output during searching and downloading, such as progress bars |
| `HtmlAgilityPack.dll` | HTML parser | Bandcamp and YouTube inputs |
| `YoutubeExplode.dll` | YouTube library | YouTube playlist input |
| `Google.Apis.YouTube.v3.dll` | YouTube Data API client | YouTube playlist input with an API key |
| `SpotifyAPI.Web.dll`, `SpotifyAPI.Web.Auth.dll` | Spotify API client and login helper | Spotify input. Needs your own Spotify developer app. |

**Libraries pulled in by the ones above**

| File | What it is | Needed by |
|---|---|---|
| `AngleSharp.dll` | HTML parser | `YoutubeExplode` |
| `EmbedIO.dll`, `Swan.Lite.dll` | Small embedded web server | `SpotifyAPI.Web.Auth`, for the local Spotify login redirect |
| `Google.Apis.dll`, `Google.Apis.Core.dll`, `Google.Apis.Auth.dll` | Google API base libraries | `Google.Apis.YouTube.v3` |
| `System.Management.dll`, `System.CodeDom.dll` | System information libraries | `Google.Apis.Auth` |
| `Newtonsoft.Json.dll` | JSON library | `SpotifyAPI.Web`, `Google.Apis.Core` |
| `System.Text.Json.dll`, `System.IO.Pipelines.dll`, `System.Text.Encodings.Web.dll`, `Microsoft.Bcl.AsyncInterfaces.dll` | JSON and async helper libraries (sldl also uses `System.Text.Json` directly) | `YoutubeExplode` |

Which library belongs to which comes from the project's dependency list (`sldl.deps.json`). The "Used for" column matches each library to sldl's documented input types.
