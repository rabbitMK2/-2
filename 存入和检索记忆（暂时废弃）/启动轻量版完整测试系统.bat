@echo off
chcp 65001 >nul
echo ========================================
echo 启动轻量级向量数据库测试系统
echo ========================================
echo.
echo [1/3] 检查 Python 环境...
python --version
echo.

echo [2/3] 检查依赖包...
python -c "import numpy" 2>nul
if errorlevel 1 (
    echo 正在安装 numpy...
    python -m pip install numpy
) else (
    echo numpy 已安装
)

python -c "import flask" 2>nul
if errorlevel 1 (
    echo 正在安装 flask...
    python -m pip install flask flask-cors
) else (
    echo flask 已安装
)
echo.

echo [3/3] 启动测试服务器...
echo.
echo ========================================
echo 服务器地址: http://localhost:5000
echo 前端界面: test_frontend.html
echo.
echo 按 Ctrl+C 停止服务器
echo ========================================
echo.

python test_server_lite.py

pause

