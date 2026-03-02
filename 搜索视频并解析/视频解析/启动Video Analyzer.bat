@echo off
chcp 65001 >nul
title Video Analyzer - 视频内容分析工具

echo.
echo ========================================
echo      Video Analyzer 启动器
echo       视频内容分析工具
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

echo 正在切换到Video Analyzer目录...
cd /d "%~dp0video-analyzer-original"
if %errorlevel% neq 0 (
    echo ❌ 错误: 无法切换到Video Analyzer目录
    echo 请检查目录是否存在
    echo.
    pause
    exit /b 1
)

echo ✅ 目录切换成功
echo.

echo 正在检查依赖包...
pip show fastapi >nul 2>&1
if %errorlevel% neq 0 (
    echo ⚠️  检测到缺少依赖包，正在安装...
    pip install -r requirements.txt --no-cache-dir
    if %errorlevel% neq 0 (
        echo ❌ 依赖包安装失败
        echo 请手动运行: pip install -r requirements.txt
        echo.
        pause
        exit /b 1
    )
    echo ✅ 依赖包安装完成
) else (
    echo ✅ 依赖包检查通过
)

echo.
echo 🚀 正在启动Video Analyzer服务...
echo.
echo 📝 功能说明:
echo    • 支持视频文件上传分析
echo    • 智能内容识别和关键帧提取
echo    • 基于DeepSeek AI生成分析报告
echo.
echo 🌐 访问地址: http://localhost:8001
echo 📱 按 Ctrl+C 停止服务
echo.
echo ========================================
echo.

python main.py

echo.
echo 服务已停止
pause
