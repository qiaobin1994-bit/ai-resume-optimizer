@echo off
cd /d %~dp0
echo Starting resume optimizer...
echo Open http://127.0.0.1:5000 in your browser
echo Close this window to stop the service
python app.py
pause
