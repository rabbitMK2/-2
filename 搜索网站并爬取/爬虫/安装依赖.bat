@echo off
chcp 65001 >nul
title Crawl4AI 依赖安装器

echo.
echo ========================================
echo    📦 Crawl4AI 依赖安装器
echo ========================================
echo.

:: 检查Python是否安装
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ 错误: 未找到Python，请先安装Python 3.8+
    echo 下载地址: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo ✅ Python 环境检查通过

:: 创建虚拟环境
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

:: 升级pip
echo 📦 升级pip...
python -m pip install --upgrade pip

:: 安装基础依赖
echo 📦 安装基础依赖...
pip install crawl4ai>=0.7.4
if errorlevel 1 (
    echo ❌ Crawl4AI安装失败
    pause
    exit /b 1
)

pip install fastapi>=0.104.0
pip install uvicorn>=0.24.0
pip install jinja2>=3.1.0
pip install python-multipart>=0.0.6
pip install aiofiles>=23.0.0
pip install pyOpenSSL>=23.0.0
pip install cryptography>=41.0.0

:: 安装Playwright
echo 🌐 安装Playwright...
pip install playwright>=1.40.0
python -m playwright install chromium
python -m playwright install --with-deps chromium

:: 运行Crawl4AI设置
echo 🔧 运行Crawl4AI设置...
crawl4ai-setup

:: 验证安装
echo 🔍 验证安装...
python -c "import crawl4ai; print('✅ Crawl4AI 安装成功')"
python -c "import fastapi; print('✅ FastAPI 安装成功')"
python -c "import uvicorn; print('✅ Uvicorn 安装成功')"

echo.
echo ========================================
echo    ✅ 依赖安装完成！
echo ========================================
echo.
echo 现在可以运行 "一键启动_爬虫测试.bat" 来启动界面
echo.

pause
