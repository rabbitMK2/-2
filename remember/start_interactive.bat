@echo off
chcp 65001 >nul
echo ================================================
echo AI长期存储系统 - 交互式服务器启动器
echo ================================================
echo.

echo 检查Python环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到Python，请先安装Python 3.8+
    pause
    exit /b 1
)

echo 检查依赖...
python -c "import networkx, flask, requests" >nul 2>&1
if errorlevel 1 (
    echo 安装依赖包...
    pip install networkx flask flask-cors requests python-dotenv
)

echo.
echo 启动交互式服务器...
echo 访问地址: http://127.0.0.1:8080
echo 按 Ctrl+C 停止服务
echo.

python interactive_server.py

pause





























