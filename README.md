# Soulseek playlist downloader - Windows setup

This folder is a complete copy of my playlist downloader scripts (built around sldl 2.6.0 for .NET 6), adopted for windows.
No credentials are included, you need your own Soulseek account creds.

## What it does
- **sldl** downloads from Soulseek: a CSV playlist, a single track, or an album.
- **renumzeropad.py** runs after downloads. When all tracks of a CSV playlist have arrived, it moves them into a folder named after the CSV and renumbers them in playlist order.
- **Nicotine+** is an optional normal Soulseek client for searching by hand. It cannot read playlist CSVs.

## Dependencies
Required:
1. **Soulseek account** (a separate account from any other Soulseek client is recommended).
2. **.NET 6 runtime** (x64, depending on your hardware) from dotnet.microsoft.com. Pick ".NET Runtime 6.0.x", not the SDK.
   .NET 6 is out of support but should still be downloadable. If you already have .NET 8 or newer,
   you can try that instead: see the comment in `dl.bat`. Not tested.
3. **Python 3** from python.org. In the installer tick "Add python.exe to PATH".
   The script uses only the standard library, so there is nothing to pip install.

Optional:
- Nicotine+ (nicotine-plus.org).
- yt-dlp + ffmpeg (`winget install yt-dlp.yt-dlp`, `winget install Gyan.FFmpeg`): only for also processing YouTube links.
  Not needed for CSV/search downloads as far as this config shows.

Do NOT swap in the newest sldl from its GitHub repo page: the project was renamed "sockseek" (v3.x) and now runs with a different
config format, my config will not work with it I think.

## Setup
1. Copy the entire contents of this repo (including the `runtimes` folder) to `C:\Tools\sldl\`.
2. Add `C:\Tools\sldl` to PATH (Start > "environment variables" > Path > New). Reopen the terminal.
3. Edit `sldl.conf`: username, password, and `path` (your download folder).
4. Edit `renumzeropad.py`: `download_folder` (the SAME folder as `path`). Use forward slashes in both files.
5. Create a folder named `csv_to_be_processed` inside the download folder.
6. Test: `dl "some artist - some song"`

If you use a different install folder, also change the script path in the `on-complete` line of `sldl.conf`.

## Usage
Playlist CSV (export from https://www.chosic.com/spotify-playlist-analyzer/):
1. Put exactly ONE csv in `csv_to_be_processed` (the script takes the first CSV it finds).
   Keep the filename simple: letters and numbers, no special characters.
2. `dl "C:/Users/YOU/Music/sldl/csv_to_be_processed/myplaylist.csv"`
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
| `dl.bat` | Wrapper that runs `dotnet sldl.dll` with the `sldl.conf` next to it. Use `dl ...` wherever the sldl docs say `sldl ...`. |
| `README.md` | Setup and usage instructions. |

### Program files

| File | Purpose |
|---|---|
| `sldl.dll` | The sldl program itself. |
| `sldl.runtimeconfig.json` | Tells .NET which runtime the program needs (.NET 6). |
| `sldl.deps.json` | Lists every library the program depends on. All DLLs below appear in it. |
| `runtimes/win/lib/net6.0/System.Management.dll` | Windows-specific version of a system library. Leave the `runtimes` folder in place. |

### Libraries

These are third-party open-source libraries that sldl is built on. They are not extra files. Not every one is used by the CSV workflow, but they ship with the program and should stay.

| File | What it is | Needed for CSV downloads? |
|---|---|---|
| `Soulseek.dll` | Soulseek network client library, the core of sldl | Yes |
| `SmallestCSVParser.dll` | Reads CSV files | Yes |
| `TagLibSharp.dll` | Reads and writes audio file tags | Probably |
| `Goblinfactory.Konsole.dll` | Terminal display library (progress bars, console layout) | Yes, for the progress display |
| `Newtonsoft.Json.dll` | JSON reading and writing | Yes |
| `System.CodeDom.dll`, `System.IO.Pipelines.dll`, `System.Text.Encodings.Web.dll`, `System.Text.Json.dll`, `Microsoft.Bcl.AsyncInterfaces.dll` | General-purpose .NET helper libraries | Yes |
| `YoutubeExplode.dll` | Fetches YouTube video and playlist information | No, only for YouTube links |
| `Google.Apis.dll`, `Google.Apis.Core.dll`, `Google.Apis.Auth.dll`, `Google.Apis.YouTube.v3.dll` | Google/YouTube API client libraries | No, only for YouTube links |
| `SpotifyAPI.Web.dll`, `SpotifyAPI.Web.Auth.dll` | Spotify API client and login helper | No, only for Spotify links |
| `EmbedIO.dll`, `Swan.Lite.dll` | Small embedded web server, probably used for the Spotify login redirect | No |
| `AngleSharp.dll`, `HtmlAgilityPack.dll` | HTML parsing, probably for reading web pages as input | Probably not |

The descriptions come from what each library is generally used for. For exact usage, check the sldl source code.
