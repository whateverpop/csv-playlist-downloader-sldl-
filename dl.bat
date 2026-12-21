@echo off
rem Wrapper: runs sldl with the sldl.conf that sits next to this file.
rem Usage: dl "search text or path\to\playlist.csv" [options]
rem If you installed a newer .NET (8 or later) instead of .NET 6, remove "rem" on the next line:
rem set DOTNET_ROLL_FORWARD=Major
dotnet "%~dp0sldl.dll" -c "%~dp0sldl.conf" %*
