@echo off
chcp 65001 >nul
echo ========================================
echo    视频分析工具对比平台 - DeepSeek版本
echo ========================================
echo.

echo 检查Python环境...
python --version
if %errorlevel% neq 0 (
    echo 错误: 未找到Python，请先安装Python 3.8+
    pause
    exit /b 1
)

echo.
echo 选择启动方式:
echo 1. 启动所有服务 (推荐)
echo 2. 只启动Video Analyzer
echo 3. 只启动BiliNote
echo 4. 打开对比页面
echo 5. 退出
echo.

set /p choice=请输入选择 (1-5): 

if "%choice%"=="1" goto start_all
if "%choice%"=="2" goto start_video
if "%choice%"=="3" goto start_bili
if "%choice%"=="4" goto open_page
if "%choice%"=="5" goto exit
goto invalid

:start_all
echo.
echo 正在启动所有服务...
echo.

echo 启动Video Analyzer (端口8001)...
start "Video Analyzer" cmd /k "cd /d D:\BaiduNetdiskDownload\奥创\视频解析\video-analyzer-original && start.bat"

timeout /t 3 /nobreak >nul

echo 启动BiliNote (端口8002)...
start "BiliNote" cmd /k "cd /d D:\BaiduNetdiskDownload\奥创\视频解析\BiliNote-original && start.bat"

timeout /t 5 /nobreak >nul

echo 打开对比页面...
start "" "%~dp0index.html"

echo.
echo 所有服务已启动！
echo Video Analyzer: http://localhost:8001
echo BiliNote: http://localhost:8002
echo 对比页面: 已自动打开
echo.
pause
goto end

:start_video
echo.
echo Starting Video Analyzer...
start "Video Analyzer" cmd /k "cd /d D:\BaiduNetdiskDownload\奥创\视频解析\video-analyzer-original && start.bat"
echo Video Analyzer started: http://localhost:8001
pause
goto end

:start_bili
echo.
echo Starting BiliNote...
start "BiliNote" cmd /k "cd /d D:\BaiduNetdiskDownload\奥创\视频解析\BiliNote-original && start.bat"
echo BiliNote started: http://localhost:8002
pause
goto end

:open_page
echo.
echo Opening comparison page...
start "" "%~dp0index.html"
echo Comparison page opened
pause
goto end

:invalid
echo.
echo Invalid choice, please run the script again
pause
goto end

:exit
echo.
echo Exiting program
goto end

:end
