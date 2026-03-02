@echo off
chcp 65001 >nul
echo ========================================
echo Milvus 向量数据库测试系统
echo ========================================
echo.

:: 检查 Python 是否安装
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未检测到 Python，请先安装 Python 3.8 或更高版本
    pause
    exit /b 1
)

echo [1/4] 检查 Python 环境...
python --version

echo.
echo [2/4] 检查依赖包...
python -c "import flask" 2>nul
if errorlevel 1 (
    echo 正在安装依赖包...
    python -m pip install -r requirements.txt
) else (
    echo 依赖包已安装
)

echo.
echo [3/4] 检查 Milvus 连接...
python -c "from pymilvus import connections; connections.connect('default', host='localhost', port='19530')" 2>nul
if errorlevel 1 (
    echo [警告] 无法连接到 Milvus 服务器
    echo.
    echo 请确保 Milvus 正在运行。可以使用以下命令启动:
    echo   docker compose -f docker-compose.yml up -d
    echo.
    echo 或者修改配置文件中的 Milvus 连接地址
    echo.
    pause
)

echo.
echo [4/4] 启动测试服务器...
echo.
echo ========================================
echo 服务器地址: http://localhost:5000
echo 前端界面: test_frontend.html
echo.
echo 按 Ctrl+C 停止服务器
echo ========================================
echo.

python test_server.py

pause

