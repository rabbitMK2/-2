@echo off
chcp 65001 >nul
title Crawl4AI 官方标准启动

echo.
echo ========================================
echo    🚀 Crawl4AI 官方标准启动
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

:: 按照官方文档检查安装
echo 🔍 检查Crawl4AI安装状态...
python -c "from crawl4ai import *; print('✅ Crawl4AI 导入成功')"
if errorlevel 1 (
    echo ❌ Crawl4AI导入失败
    echo 请运行: pip install -U crawl4ai
    pause
    exit /b 1
)

:: 运行官方标准测试
echo 🧪 运行官方标准测试...
python 官方标准测试.py
if errorlevel 1 (
    echo ⚠️ 官方标准测试失败，但程序仍可运行
)

:: 启动简化版应用
echo 🚀 启动简化版应用...
echo 📱 访问地址: http://localhost:8000
echo 🔧 按 Ctrl+C 停止服务
echo.

python app_simple.py

pause
