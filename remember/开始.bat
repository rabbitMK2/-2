@echo off
chcp 65001 >nul
setlocal enabledelayedexpansion
cd /d %~dp0

title AI长期存储系统 - 启动菜单

:menu
cls
echo ================================================
echo            AI长期存储系统 - 启动菜单
echo ================================================
echo 1) 启动存储服务器 (5002)
echo 2) 启动图片服务器 (5001)
echo 3) 打开主页面 (主页面.html)
echo 4) 一键启动全部 (5002, 5001, 页面)
echo 5) 退出
echo ================================================
set /p choice=请选择 [1-5]: 

if "%choice%"=="1" goto start5002
if "%choice%"=="2" goto start5001
if "%choice%"=="3" goto openpage
if "%choice%"=="4" goto startall
if "%choice%"=="5" goto end
echo 无效选择，请重试。
pause
goto menu

:start5002
start "存储服务器" cmd /c ^"\"%~dp0启动存储服务.bat\" /nopause^"
goto menu

:start5001
start "图片服务器" cmd /c ^"\"%~dp0启动图片服务.bat\" /nopause^"
goto menu

:openpage
start "页面" explorer "%~dp0主页面.html"
goto menu

:startall
start "全部启动" cmd /c ^"\"%~dp0start_all_enhanced.bat\" /nopause^"
goto menu

:end
endlocal
exit /b 0



