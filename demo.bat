@echo off
setlocal
set PYTHONUTF8=1
cd /d "%~dp0"
chcp 65001 >nul
python radar.py --demo --open
pause
