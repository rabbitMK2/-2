@echo off
REM Use ASCII-only to avoid cmd parsing issues on UTF-8/BOM
cd /d %~dp0

REM Parse optional /nopause argument
set "_NO_PAUSE=0"
if /i "%~1"=="/nopause" set "_NO_PAUSE=1"

echo Starting Storage Server (5002)...
if exist requirements.txt (
  python -m pip install -r requirements.txt >nul 2>&1
)

if not exist logs mkdir logs >nul 2>&1
start "StorageServer" cmd /c python -u storage_server.py 1>logs\storage_server.out.log 2>logs\storage_server.err.log

echo Waiting for health...
for /l %%i in (1,1,10) do (
  powershell -NoProfile -Command "try { (Invoke-RestMethod -Uri 'http://127.0.0.1:5002/health' -Method GET -TimeoutSec 2) ^| Out-Null; exit 0 } catch { exit 1 }" >nul 2>&1
  if %errorlevel%==0 goto ready
  timeout /t 1 >nul
)
echo Warning: storage server may not be ready. Check port or firewall.
goto end

:ready
echo Storage server ready: http://127.0.0.1:5002

:end
if "%_NO_PAUSE%"=="0" (
  echo.
  echo Press any key to close...
  pause >nul
)
exit /b 0



