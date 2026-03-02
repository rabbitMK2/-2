@echo off
chcp 65001 >nul
echo ========================================
echo 启动媒体信息搜索测试平台
echo ========================================
echo.

REM 切换到项目目录
cd /d "D:\BaiduNetdiskDownload\奥创\媒体信息搜索"

REM 检查Python
echo 检查Python环境...
python --version
if errorlevel 1 (
    echo 错误: 未找到Python，请先安装Python 3.7+
    pause
    exit /b 1
)

REM 安装依赖
echo 安装依赖包...
pip install -r requirements.txt

REM 启动应用
echo.
echo 启动应用...
echo 访问地址: http://localhost:5001
echo 按 Ctrl+C 停止服务
echo.
python media_search_frontend.py

pause
