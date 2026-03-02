@echo off
chcp 65001 >nul
echo ================================================
echo AI长期存储系统启动器
echo ================================================
echo.

echo 检查Python环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到Python，请先安装Python 3.8+
    pause
    exit /b 1
)

echo 安装依赖包...
pip install -r requirements.txt

echo.
echo 启动系统...
python start.py

pause





























