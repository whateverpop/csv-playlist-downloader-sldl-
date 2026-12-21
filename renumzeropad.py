import csv
import re
import shutil
from pathlib import Path

# --- EDIT THIS ---------------------------------------------------------
# Must be the same folder as "path" in sldl.conf. Use forward slashes.
download_folder = Path("C:/Users/YOUR_WINDOWS_NAME/Music/sldl")
# -----------------------------------------------------------------------

csv_folder = download_folder / "csv_to_be_processed"
allowed_exts = {".mp3", ".flac", ".wav"}

# Pick the first CSV in the folder (keep only ONE CSV in there at a time)
csv_file = next(csv_folder.glob("*.csv"), None)
if csv_file is None:
    print("No CSV in csv_to_be_processed, nothing to do")
    raise SystemExit(0)

# Folder named after the CSV (filename without extension)
playlist_folder = download_folder / csv_file.stem
playlist_folder.mkdir(exist_ok=True)

# Read CSV to determine number of tracks
with csv_file.open(newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    expected_tracks = sum(1 for _ in reader)

# Collect downloaded files (names start with the row number)
files_with_rows = []
for f in download_folder.iterdir():
    if f.is_file() and f.suffix.lower() in allowed_exts:
        m = re.match(r"(\d+)\s+(.*)", f.name)
        if m:
            row_after = int(m.group(1)) - 1  # subtract 1 from row
            files_with_rows.append((f, row_after, m.group(2)))

# Check if all tracks have been downloaded
if len(files_with_rows) < expected_tracks:
    print("waiting on completion")
else:
    # Determine zero-padding
    max_row_after = max(row for _, row, _ in files_with_rows)
    num_digits = max(3, len(str(max_row_after)))

    # Move and rename files into the playlist folder
    for f, row, rest in files_with_rows:
        new_name = f"{str(row).zfill(num_digits)} {rest}"
        new_path = playlist_folder / new_name
        if new_path.exists():
            print(f"Skipping {f.name}, {new_name} already exists")
        else:
            shutil.move(str(f), new_path)
            print(f"Moved and renamed {f.name} -> {new_path}")
