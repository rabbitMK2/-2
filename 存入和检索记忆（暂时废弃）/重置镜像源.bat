@echo off
chcp 65001 >nul
echo ========================================
echo 重置 Docker 镜像源
echo ========================================
echo.
echo 当前镜像源有问题，建议使用官方源
echo.

比对配置路径
set "config_file=%APPDATA%\Docker\settings.json"

echo 配置路径: %config_file%
echo.

echo 方法1: 通过 Docker Desktop 手动配置
echo.
echo 步骤:
echo 1. 打开 Docker Desktop
echo 2. Settings ^> Docker Engine
echo 3. 清空 registry-mirrors 配置
echo 4. 点击 Apply ^& Restart
echo.
echo 或者直接删除镜像源配置，使用官方源
echo.

pause

