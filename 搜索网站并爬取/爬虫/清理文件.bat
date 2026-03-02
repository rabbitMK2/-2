@echo off
chcp 65001 >nul
title 清理不需要的文件

echo.
echo ========================================
echo    🗑️ 清理不需要的文件
echo ========================================
echo.

:: 创建垃圾文件回收站目录
echo 📁 创建垃圾文件回收站目录...
if not exist "D:\BaiduNetdiskDownload\奥创\垃圾文件回收站" (
    mkdir "D:\BaiduNetdiskDownload\奥创\垃圾文件回收站"
    echo ✅ 垃圾文件回收站创建成功
) else (
    echo ✅ 垃圾文件回收站已存在
)

:: 移动不需要的文件
echo.
echo 🗑️ 移动不需要的文件...

:: 移动测试和检查文件
if exist "检查参数.py" (
    move "检查参数.py" "D:\BaiduNetdiskDownload\奥创\垃圾文件回收站\"
    echo ✅ 移动: 检查参数.py
)

if exist "最小测试.py" (
    move "最小测试.py" "D:\BaiduNetdiskDownload\奥创\垃圾文件回收站\"
    echo ✅ 移动: 最小测试.py
)

if exist "test_crawler.py" (
    move "test_crawler.py" "D:\BaiduNetdiskDownload\奥创\垃圾文件回收站\"
    echo ✅ 移动: test_crawler.py
)

if exist "检查环境.py" (
    move "检查环境.py" "D:\BaiduNetdiskDownload\奥创\垃圾文件回收站\"
    echo ✅ 移动: 检查环境.py
)

:: 移动多余的启动脚本
if exist "启动并测试.bat" (
    move "启动并测试.bat" "D:\BaiduNetdiskDownload\奥创\垃圾文件回收站\"
    echo ✅ 移动: 启动并测试.bat
)

if exist "修复版启动.bat" (
    move "修复版启动.bat" "D:\BaiduNetdiskDownload\奥创\垃圾文件回收站\"
    echo ✅ 移动: 修复版启动.bat
)

if exist "测试启动.ps1" (
    move "测试启动.ps1" "D:\BaiduNetdiskDownload\奥创\垃圾文件回收站\"
    echo ✅ 移动: 测试启动.ps1
)

:: 移动说明文档
if exist "问题修复说明.md" (
    move "问题修复说明.md" "D:\BaiduNetdiskDownload\奥创\垃圾文件回收站\"
    echo ✅ 移动: 问题修复说明.md
)

if exist "参数问题修复.md" (
    move "参数问题修复.md" "D:\BaiduNetdiskDownload\奥创\垃圾文件回收站\"
    echo ✅ 移动: 参数问题修复.md
)

if exist "依赖问题修复.md" (
    move "依赖问题修复.md" "D:\BaiduNetdiskDownload\奥创\垃圾文件回收站\"
    echo ✅ 移动: 依赖问题修复.md
)

echo.
echo ========================================
echo    ✅ 文件清理完成
echo ========================================
echo.
echo 📁 保留的核心文件:
echo    - app.py (主程序)
echo    - requirements.txt (依赖列表)
echo    - 一键启动_爬虫测试.bat (主启动脚本)
echo    - 安装依赖.bat (依赖安装脚本)
echo    - 快速修复.bat (快速修复脚本)
echo    - 简单测试.py (简单测试脚本)
echo    - templates/ (模板目录)
echo    - static/ (静态文件目录)
echo    - README.md (说明文档)
echo    - 使用说明.txt (使用指南)
echo.
echo 📁 已移动到垃圾回收站的文件:
echo    - 各种测试和检查脚本
echo    - 多余的启动脚本
echo    - 修复说明文档
echo.

pause
