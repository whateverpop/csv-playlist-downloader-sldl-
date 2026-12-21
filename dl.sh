#!/bin/sh
# Linux wrapper: runs sldl with the sldl.conf that sits next to this file.
# Usage: dl.sh "search text or /path/to/playlist.csv" [options]
# If you installed a newer .NET (8 or later) instead of .NET 6, uncomment the next line:
# export DOTNET_ROLL_FORWARD=Major
DIR="$(cd "$(dirname "$(readlink -f "$0")")" && pwd)"
exec dotnet "$DIR/sldl.dll" -c "$DIR/sldl.conf" "$@"
