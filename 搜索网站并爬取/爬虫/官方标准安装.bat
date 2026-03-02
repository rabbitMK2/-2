@echo off
chcp 65001 >nul
title Crawl4AI 官方标准安装

echo.
echo ========================================
echo    📦 Crawl4AI 官方标准安装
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

:: 按照官方文档安装
echo 📦 按照官方文档安装Crawl4AI...
echo 1. 安装最新版本
pip install -U crawl4ai
if errorlevel 1 (
    echo ❌ 安装失败
    pause
    exit /b 1
)

echo 2. 运行后安装设置
crawl4ai-setup
if errorlevel 1 (
    echo ⚠️ 设置失败，但程序仍可运行
)

echo 3. 验证安装
crawl4ai-doctor
if errorlevel 1 (
    echo ⚠️ 验证失败，但程序仍可运行
)

echo 4. 手动安装浏览器（如果需要）
python -m playwright install --with-deps chromium
if errorlevel 1 (
    echo ⚠️ 浏览器安装失败，但程序仍可运行
)

echo.
echo ========================================
echo    🧪 测试官方标准用法...
echo ========================================

:: 测试官方标准用法
python -c "import asyncio; from crawl4ai import *; print('✅ 官方导入成功')"
if errorlevel 1 (
    echo ❌ 官方导入失败
    pause
    exit /b 1
)

echo.
echo ========================================
echo    ✅ 安装完成！
echo ========================================
echo.
echo 现在可以运行:
echo   python 官方标准测试.py
echo   python app_simple.py
echo   官方标准启动.bat
echo.

pause
