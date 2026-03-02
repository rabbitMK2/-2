@echo off
chcp 65001 >nul
title Crawl4AI 简单启动

echo.
echo ========================================
echo    🚀 Crawl4AI 简单启动
echo ========================================
echo.

:: 检查Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python未安装
    pause
    exit /b 1
)

echo ✅ Python环境正常

:: 检查app.py
if not exist "app.py" (
    echo ❌ app.py文件不存在
    pause
    exit /b 1
)

echo ✅ app.py文件存在

:: 启动应用
echo 🚀 启动应用...
echo 📱 访问地址: http://localhost:8000
echo 🔧 按 Ctrl+C 停止服务
echo.

python app.py

pause
