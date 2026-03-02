@echo off
chcp 65001 >nul
SETLOCAL ENABLEDELAYEDEXPANSION

REM 切换到脚本所在目录
cd /d %~dp0

REM 解析可选参数：/nopause 时结尾不暂停
set "_NO_PAUSE=0"
if /i "%~1"=="/nopause" set "_NO_PAUSE=1"

echo ================================================
echo AI长期存储系统 - 一键启动
echo ================================================
echo.

echo 检查Python环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到Python，请先安装Python 3.8+
    if "%_NO_PAUSE%"=="0" pause
    exit /b 1
)

echo 检查并安装依赖...
if exist requirements.txt (
    python -m pip install -r requirements.txt >nul 2>&1
)
python - <<PY
import importlib, sys
missing = []
for m in ["flask", "flask_cors"]:
    try:
        importlib.import_module(m)
    except Exception:
        missing.append(m)
if missing:
    print("MISSING:"+",".join(missing))
    sys.exit(1)
print("OK")
PY
if errorlevel 1 (
    echo 安装缺失依赖...
    python -m pip install flask flask-cors >nul 2>&1
)

echo 启动存储服务器 (5002)...
start "存储服务器" cmd /c ^"\"%~dp0启动存储服务.bat\" /nopause^"

echo 启动图片服务器 (5001)...
start "图片服务器" cmd /c ^"\"%~dp0启动图片服务.bat\" /nopause^"

echo 等待服务启动...
set /a _retries=0
:wait_loop
>nul 2>&1 (powershell -NoProfile -Command "try { (Invoke-RestMethod -Uri 'http://127.0.0.1:5002/health' -Method GET -TimeoutSec 2) ^| Out-Null; exit 0 } catch { exit 1 }")
if %errorlevel% NEQ 0 (
    set /a _retries+=1
    if !_retries! GEQ 10 (
        echo 存储服务器(5002)未就绪，请检查是否被防火墙或端口占用阻止。
        echo 仍将打开页面，但可能无法连接到 5002。
        goto open_page
    )
    timeout /t 1 >nul
    goto wait_loop
)

echo 存储服务器(5002)就绪。

:open_page
echo 打开主页面...
start "" explorer "%~dp0主页面.html"

echo.
echo 已启动：
echo - 存储服务器: http://127.0.0.1:5002
echo - 图片服务器: http://127.0.0.1:5001
echo - 页面: 主页面.html
echo ================================================
echo 关闭此窗口不影响已启动的服务。

if "%_NO_PAUSE%"=="0" (
  echo.
  echo 按任意键关闭窗口...
  pause >nul
)
ENDLOCAL

