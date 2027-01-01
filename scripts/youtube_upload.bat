@echo off
rem Drag a house preview .mp4 onto this file (or use right-click > Send to > YouTube upload).
rem The .txt with the same name supplies title, description, tags and playlist.
"C:\Program Files\Python313\python.exe" "%~dp0youtube_upload.py" %*
echo.
pause
