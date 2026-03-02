@echo off
chcp 65001 >nul
echo ========================================
echo 启动修复版媒体搜索 - 集成秘塔AI
echo ========================================
echo.

cd /d "D:\BaiduNetdiskDownload\奥创\媒体信息搜索"

echo 安装依赖包...
pip install flask flask-cors requests beautifulsoup4 ddgs

echo.
echo 启动修复版媒体搜索应用...
echo 访问地址: http://localhost:5007
echo 这个版本修复了原有搜索问题，集成秘塔AI作为保底方案
echo.

python fixed_media_search.py

pause
