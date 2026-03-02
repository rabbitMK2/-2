@echo off
REM Use ASCII-only to avoid cmd parsing issues on UTF-8/BOM
cd /d %~dp0

REM Parse optional /nopause argument
set "_NO_PAUSE=0"
if /i "%~1"=="/nopause" set "_NO_PAUSE=1"

echo Starting Image Server (5001)...
if exist requirements.txt (
  python -m pip install -r requirements.txt >nul 2>&1
)

if not exist logs mkdir logs >nul 2>&1
start "ImageServer" cmd /c python -u simple_image_server.py 1>logs\image_server.out.log 2>logs\image_server.err.log

echo Waiting for health...
for /l %%i in (1,1,10) do (
  powershell -NoProfile -Command "try { (Invoke-RestMethod -Uri 'http://127.0.0.1:5001/health' -Method GET -TimeoutSec 2) ^| Out-Null; exit 0 } catch { exit 1 }" >nul 2>&1
  if %errorlevel%==0 goto ready
  timeout /t 1 >nul
)
echo Warning: image server may not be ready. Check port or firewall.
goto end

:ready
echo Image server ready: http://127.0.0.1:5001

:end
if "%_NO_PAUSE%"=="0" (
  echo.
  echo Press any key to close...
  pause >nul
)
exit /b 0





