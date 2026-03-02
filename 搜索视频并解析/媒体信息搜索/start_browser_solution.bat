@echo off
chcp 65001 >nul
echo ========================================
echo 启动浏览器解决方案 - 媒体搜索
echo ========================================
echo.

cd /d "D:\BaiduNetdiskDownload\奥创\媒体信息搜索"

echo 安装依赖包...
pip install selenium flask flask-cors requests beautifulsoup4

echo.
echo 启动浏览器解决方案应用...
echo 访问地址: http://localhost:5006
echo 这个版本使用浏览器解决方案避免扩展干扰
echo.

python browser_media_search.py

pause
