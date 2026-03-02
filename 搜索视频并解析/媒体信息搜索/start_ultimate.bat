@echo off
chcp 65001 >nul
echo ========================================
echo 启动终极搜索解决方案
echo ========================================
echo.

cd /d "D:\BaiduNetdiskDownload\奥创\媒体信息搜索"

echo 启动终极搜索应用...
echo 访问地址: http://localhost:5008
echo 这个版本完全避免浏览器扩展干扰
echo.

python ultimate_search.py

pause
