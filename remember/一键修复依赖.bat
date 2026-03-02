@echo off
chcp 65001 >nul
setlocal
cd /d %~dp0

REM 解析可选参数：/nopause 时结尾不暂停
set "_NO_PAUSE=0"
if /i "%~1"=="/nopause" set "_NO_PAUSE=1"

echo ================================================
echo 一键修复依赖并重启服务
echo ================================================

if not exist requirements.txt (
  echo 未找到requirements.txt
  goto restart
)

echo 安装/修复依赖...
pip install -r requirements.txt || goto end

:restart
echo 重启服务...
call "启动存储服务.bat"
call "启动图片服务.bat"

echo 完成。
endlocal
if "%_NO_PAUSE%"=="0" (
  echo.
  echo 按任意键关闭窗口...
  pause >nul
)
exit /b 0



