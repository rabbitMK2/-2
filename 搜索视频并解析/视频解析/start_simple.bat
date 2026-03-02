@echo off
title Video Analysis Tools Platform
echo.
echo ========================================
echo    Video Analysis Tools Platform
echo         DeepSeek Version
echo ========================================
echo.

echo Checking Python environment...
python --version
if %errorlevel% neq 0 (
    echo Error: Python not found!
    pause
    exit /b 1
)

echo.
echo Starting Video Analyzer (Port 8001)...
start "Video Analyzer" cmd /k "cd /d D:\BaiduNetdiskDownload\奥创\视频解析\video-analyzer-original && start.bat"

timeout /t 3 /nobreak >nul

echo Starting BiliNote (Port 8002)...
start "BiliNote" cmd /k "cd /d D:\BaiduNetdiskDownload\奥创\视频解析\BiliNote-original && start.bat"

timeout /t 5 /nobreak >nul

echo Opening comparison page...
start "" "%~dp0index.html"

echo.
echo All services started!
echo Video Analyzer: http://localhost:8001
echo BiliNote: http://localhost:8002
echo Comparison page: Auto-opened
echo.
echo Press any key to exit...
pause >nul
