@echo off
setlocal
set PYTHONUTF8=1
set HTTP_PROXY=http://127.0.0.1:7892
set HTTPS_PROXY=http://127.0.0.1:7892
cd /d "%~dp0"
chcp 65001 >nul
python radar.py --open
if errorlevel 1 (
  echo.
  echo 采集失败。请确认代理客户端已运行，且 7892 是 HTTP 或混合端口。
  echo 离线体验可双击 demo.bat。
)
pause
