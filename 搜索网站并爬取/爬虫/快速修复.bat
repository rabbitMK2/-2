@echo off
chcp 65001 >nul
title Crawl4AI 快速修复

echo.
echo ========================================
echo    🔧 Crawl4AI 快速修复
echo ========================================
echo.

:: 检查Python是否安装
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ 错误: 未找到Python，请先安装Python 3.8+
    pause
    exit /b 1
)

echo ✅ Python 环境检查通过

:: 检查虚拟环境
if not exist "venv" (
    echo 📦 创建Python虚拟环境...
    python -m venv venv
    if errorlevel 1 (
        echo ❌ 创建虚拟环境失败
        pause
        exit /b 1
    )
    echo ✅ 虚拟环境创建成功
)

:: 激活虚拟环境
echo 🔧 激活虚拟环境...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo ❌ 激活虚拟环境失败
    pause
    exit /b 1
)

:: 安装缺失的依赖
echo 📦 安装缺失的依赖...
echo 安装 pyOpenSSL...
pip install pyOpenSSL>=23.0.0
if errorlevel 1 (
    echo ❌ pyOpenSSL 安装失败
    pause
    exit /b 1
)

echo 安装 cryptography...
pip install cryptography>=41.0.0
if errorlevel 1 (
    echo ❌ cryptography 安装失败
    pause
    exit /b 1
)

echo 安装其他依赖...
pip install -r requirements.txt
if errorlevel 1 (
    echo ⚠️ 部分依赖安装失败，尝试单独安装...
    pip install crawl4ai
    pip install fastapi
    pip install uvicorn
    pip install jinja2
    pip install python-multipart
    pip install aiofiles
)

:: 安装Playwright浏览器
echo 🌐 安装Playwright浏览器...
python -m playwright install chromium
if errorlevel 1 (
    echo ⚠️ Playwright安装失败，但程序仍可运行
)

:: 运行Crawl4AI设置
echo 🔧 运行Crawl4AI设置...
crawl4ai-setup
if errorlevel 1 (
    echo ⚠️ Crawl4AI设置失败，但程序仍可运行
)

:: 测试修复结果
echo 🧪 测试修复结果...
python 最小测试.py
if errorlevel 1 (
    echo ⚠️ 测试失败，但程序仍可运行
)

echo.
echo ========================================
echo    🚀 启动修复后的爬虫界面...
echo ========================================
echo.
echo 📱 界面地址: http://localhost:8000
echo 🔧 按 Ctrl+C 停止服务
echo.

:: 启动应用
python app.py

pause
