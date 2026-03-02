@echo off
chcp 65001 >nul
title 视频分析工具对比平台

echo.
echo ========================================
echo      视频分析工具对比平台
echo         DeepSeek AI版本
echo ========================================
echo.

echo 正在检查Python环境...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ 错误: 未找到Python环境
    echo 请先安装Python 3.8或更高版本
    echo.
    pause
    exit /b 1
)

echo ✅ Python环境检查通过
echo.

echo 🚀 正在启动所有服务...
echo.

echo 📝 启动Video Analyzer (端口8001)...
start "Video Analyzer" cmd /k "cd /d D:\BaiduNetdiskDownload\奥创\视频解析\video-analyzer-original && python main.py"

timeout /t 3 /nobreak >nul

echo 📝 启动BiliNote (端口8002)...
start "BiliNote" cmd /k "cd /d D:\BaiduNetdiskDownload\奥创\视频解析\BiliNote-original && python main.py"

timeout /t 5 /nobreak >nul

echo 📝 打开对比页面...
start "" "D:\BaiduNetdiskDownload\奥创\视频解析\index.html"

echo.
echo ✅ 所有服务已启动！
echo.
echo 🌐 访问地址:
echo    • Video Analyzer: http://localhost:8001
echo    • BiliNote: http://localhost:8002
echo    • 对比页面: 已自动打开
echo.
echo 📱 关闭此窗口不会停止服务
echo    要停止服务，请关闭对应的命令行窗口
echo.
echo ========================================
echo.
pause
