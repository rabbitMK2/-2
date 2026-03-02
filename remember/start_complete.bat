@echo off
chcp 65001 >nul
echo ================================================
echo AI长期存储系统 - 完整版启动器
echo ================================================
echo.

REM 解析可选参数：/nopause 时结尾不暂停
set "_NO_PAUSE=0"
if /i "%~1"=="/nopause" set "_NO_PAUSE=1"

echo 检查Python环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到Python，请先安装Python 3.8+
    if "%_NO_PAUSE%"=="0" pause
    exit /b 1
)

echo 检查依赖...
python -c "import flask, requests" >nul 2>&1
if errorlevel 1 (
    echo 安装依赖包...
    pip install flask requests
)

echo.
echo 启动图片服务器...
start "图片服务器" cmd /c python -u simple_image_server.py

echo 等待图片服务器启动...
timeout 3 >nul

echo.
echo 启动完成！
echo ================================================
echo 系统访问地址:
echo 主应用: http://127.0.0.1:8080
echo 图片服务器: http://127.0.0.1:5001
echo ================================================
echo.
echo 或者直接打开 complete_system.html 文件
echo.
if "%_NO_PAUSE%"=="0" (
  echo 按任意键退出...
  pause >nul
)





