@echo off
chcp 65001 >nul
echo 启动信息搜索测试前端...
echo.

REM 检查Python
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到Python，请先安装Python 3.7+
    pause
    exit /b 1
)

REM 安装依赖
echo 安装依赖包...
pip install Flask==2.3.3 Flask-CORS==4.0.0 requests==2.31.0

REM 启动应用
echo.
echo 启动Flask应用...
echo 访问地址: http://localhost:5000
echo 按 Ctrl+C 停止服务
echo.
python search_frontend.py

pause