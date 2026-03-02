@echo off
chcp 65001 >nul
title 清理无用文件

echo.
echo ========================================
echo    🗑️ 清理无用文件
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

:: 移动无用的文件
echo.
echo 🗑️ 移动无用文件...

:: 移动复杂的测试和检查文件
if exist "全面诊断.py" (
    move "全面诊断.py" "D:\BaiduNetdiskDownload\奥创\垃圾文件回收站\"
    echo ✅ 移动: 全面诊断.py
)

if exist "详细安装依赖.py" (
    move "详细安装依赖.py" "D:\BaiduNetdiskDownload\奥创\垃圾文件回收站\"
    echo ✅ 移动: 详细安装依赖.py
)

if exist "基础环境测试.py" (
    move "基础环境测试.py" "D:\BaiduNetdiskDownload\奥创\垃圾文件回收站\"
    echo ✅ 移动: 基础环境测试.py
)

if exist "启动检查.py" (
    move "启动检查.py" "D:\BaiduNetdiskDownload\奥创\垃圾文件回收站\"
    echo ✅ 移动: 启动检查.py
)

if exist "安全启动.py" (
    move "安全启动.py" "D:\BaiduNetdiskDownload\奥创\垃圾文件回收站\"
    echo ✅ 移动: 安全启动.py
)

if exist "测试修复.py" (
    move "测试修复.py" "D:\BaiduNetdiskDownload\奥创\垃圾文件回收站\"
    echo ✅ 移动: 测试修复.py
)

if exist "调试结果结构.py" (
    move "调试结果结构.py" "D:\BaiduNetdiskDownload\奥创\垃圾文件回收站\"
    echo ✅ 移动: 调试结果结构.py
)

if exist "环境检查.py" (
    move "环境检查.py" "D:\BaiduNetdiskDownload\奥创\垃圾文件回收站\"
    echo ✅ 移动: 环境检查.py
)

:: 移动多余的启动脚本
if exist "快速修复.bat" (
    move "快速修复.bat" "D:\BaiduNetdiskDownload\奥创\垃圾文件回收站\"
    echo ✅ 移动: 快速修复.bat
)

if exist "简单启动.bat" (
    move "简单启动.bat" "D:\BaiduNetdiskDownload\奥创\垃圾文件回收站\"
    echo ✅ 移动: 简单启动.bat
)

if exist "清理文件.bat" (
    move "清理文件.bat" "D:\BaiduNetdiskDownload\奥创\垃圾文件回收站\"
    echo ✅ 移动: 清理文件.bat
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

if exist "启动问题解决方案.md" (
    move "启动问题解决方案.md" "D:\BaiduNetdiskDownload\奥创\垃圾文件回收站\"
    echo ✅ 移动: 启动问题解决方案.md
)

if exist "爬取问题修复说明.md" (
    move "爬取问题修复说明.md" "D:\BaiduNetdiskDownload\奥创\垃圾文件回收站\"
    echo ✅ 移动: 爬取问题修复说明.md
)

if exist "问题解决方案总结.md" (
    move "问题解决方案总结.md" "D:\BaiduNetdiskDownload\奥创\垃圾文件回收站\"
    echo ✅ 移动: 问题解决方案总结.md
)

if exist "依赖问题修复.md" (
    move "依赖问题修复.md" "D:\BaiduNetdiskDownload\奥创\垃圾文件回收站\"
    echo ✅ 移动: 依赖问题修复.md
)

if exist "最终修复说明.md" (
    move "最终修复说明.md" "D:\BaiduNetdiskDownload\奥创\垃圾文件回收站\"
    echo ✅ 移动: 最终修复说明.md
)

if exist "详细使用指南.txt" (
    move "详细使用指南.txt" "D:\BaiduNetdiskDownload\奥创\垃圾文件回收站\"
    echo ✅ 移动: 详细使用指南.txt
)

if exist "最终使用指南.txt" (
    move "最终使用指南.txt" "D:\BaiduNetdiskDownload\奥创\垃圾文件回收站\"
    echo ✅ 移动: 最终使用指南.txt
)

echo.
echo ========================================
echo    ✅ 文件清理完成
echo ========================================
echo.
echo 📁 保留的核心文件:
echo    - app.py (主程序 - 成功版本)
echo    - app_simple.py (简化版程序)
echo    - 官方标准测试.py (官方标准测试)
echo    - 官方标准安装.bat (官方标准安装)
echo    - 官方标准启动.bat (官方标准启动)
echo    - 官方标准使用指南.md (使用指南)
echo    - requirements.txt (依赖列表)
echo    - 一键启动_爬虫测试.bat (主启动脚本)
echo    - 安装依赖.bat (依赖安装脚本)
echo    - 简单测试.py (简单测试脚本)
echo    - templates/ (模板目录)
echo    - static/ (静态文件目录)
echo    - results/ (结果目录)
echo    - README.md (说明文档)
echo    - 使用说明.txt (使用指南)
echo.
echo 📁 已移动到垃圾回收站的文件:
echo    - 各种复杂的测试和检查脚本
echo    - 多余的启动脚本
echo    - 修复说明文档
echo    - 问题诊断工具
echo.

pause
