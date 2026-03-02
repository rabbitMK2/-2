@echo off
chcp 65001 >nul
echo ========================================
echo 配置 Docker 国内镜像源
echo ========================================
echo.

:: 检查 Docker 是否运行
docker info >nul 2>&1
if errorlevel 1 (
    echo [错误] Docker 未运行！
    echo 请先启动 Docker Desktop
    pause
    exit /b 1
)

echo [1/3] 正在配置镜像源...
echo.

:: 创建临时配置文件
echo {> "%TEMP%\docker-config.json"
echo   "registry-mirrors": [>> "%TEMP%\docker-config.json"
echo     "https://docker.mirrors.ustc.edu.cn",>> "%TEMP%\docker-config.json"
echo     "https://hub-mirror.c.163.com",>> "%TEMP%\docker-config.json"
echo     "https://mirror.baidubce.com">> "%TEMP%\docker-config.json"
echo   ]>> "%TEMP%\docker-config.json"
echo }>> "%TEMP%\docker-config.json"

echo.
echo [2/3] 配置文件已生成
echo 内容:
type "%TEMP%\docker-config.json"
echo.

echo [3/3] 请手动完成配置:
echo.
echo 步骤:
echo   1. 打开 Docker Desktop
echo   2. 点击右上角 Settings (齿轮图标)
echo   3. 选择 Docker Engine
echo   4. 复制上面的配置内容
echo   5. 粘贴到右侧编辑器
echo   6. 点击 "Apply & Restart"
echo.
echo 或者手动编辑文件:
echo   %APPDATA%\Docker\settings.json
echo.

echo 配置文件已保存到:
echo   %TEMP%\docker-config.json
echo.

pause

