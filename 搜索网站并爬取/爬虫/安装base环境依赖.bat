@echo off
chcp 65001 >nul
title 在base环境中安装依赖

echo.
echo ========================================
echo    📦 在base环境中安装依赖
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

:: 显示当前环境
echo 🔍 当前Python环境:
python -c "import sys; print('Python路径:', sys.executable)"
python -c "import sys; print('Python版本:', sys.version)"

echo.
echo 📦 安装缺失的依赖...

:: 安装pyOpenSSL
echo 安装 pyOpenSSL...
pip install pyOpenSSL>=23.0.0
if errorlevel 1 (
    echo ❌ pyOpenSSL 安装失败
    echo 尝试使用conda安装...
    conda install pyopenssl -y
    if errorlevel 1 (
        echo ❌ conda安装也失败
        pause
        exit /b 1
    )
) else (
    echo ✅ pyOpenSSL 安装成功
)

:: 安装cryptography
echo 安装 cryptography...
pip install cryptography>=41.0.0
if errorlevel 1 (
    echo ❌ cryptography 安装失败
    echo 尝试使用conda安装...
    conda install cryptography -y
    if errorlevel 1 (
        echo ❌ conda安装也失败
        pause
        exit /b 1
    )
) else (
    echo ✅ cryptography 安装成功
)

:: 安装其他依赖
echo 安装其他依赖...
pip install crawl4ai>=0.7.4
pip install fastapi>=0.104.0
pip install uvicorn>=0.24.0
pip install jinja2>=3.1.0
pip install python-multipart>=0.0.6
pip install aiofiles>=23.0.0

:: 安装Playwright
echo 安装 Playwright...
pip install playwright>=1.40.0
python -m playwright install chromium

:: 运行Crawl4AI设置
echo 运行Crawl4AI设置...
crawl4ai-setup

echo.
echo ========================================
echo    🧪 测试安装结果...
echo ========================================

:: 测试OpenSSL
echo 测试OpenSSL...
python -c "import OpenSSL; print('✅ OpenSSL 导入成功')"
if errorlevel 1 (
    echo ❌ OpenSSL 测试失败
) else (
    echo ✅ OpenSSL 测试通过
)

:: 测试Crawl4AI
echo 测试Crawl4AI...
python -c "from crawl4ai import AsyncWebCrawler; print('✅ Crawl4AI 导入成功')"
if errorlevel 1 (
    echo ❌ Crawl4AI 测试失败
) else (
    echo ✅ Crawl4AI 测试通过
)

echo.
echo ========================================
echo    🚀 启动爬虫界面...
echo ========================================
echo.
echo 📱 界面地址: http://localhost:8000
echo 🔧 按 Ctrl+C 停止服务
echo.

:: 启动应用
python app.py

pause
