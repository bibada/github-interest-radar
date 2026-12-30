@echo off
setlocal
set PYTHONUTF8=1
cd /d "%~dp0"
chcp 65001 >nul
python radar.py --open
if errorlevel 1 (
  echo.
  echo 采集失败。请检查网络或 Python 安装；离线演示可双击 demo.bat。
)
pause
