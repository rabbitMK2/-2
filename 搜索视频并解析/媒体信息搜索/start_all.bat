@echo off
chcp 65001
title B站视频搜索系统启动器

echo ========================================
echo    B站视频搜索系统启动器
echo ========================================
echo.

echo 正在检查项目状态...
echo.

echo [1/3] Python API 项目
if exist "bilibili-api-python\video_search.py" (
    echo ✓ Python项目文件已就绪
    echo   运行命令: cd bilibili-api-python ^&^& python video_search.py
) else (
    echo ✗ Python项目文件缺失
)
echo.

echo [2/2] Bilibili Parse 项目
if exist "bilibili-parse\bilibili_parse.py" (
    echo ✓ Bilibili Parse项目文件已就绪
    echo   运行命令: cd bilibili-parse ^&^& python bilibili_parse.py
) else (
    echo ✗ Bilibili Parse项目文件缺失
)
echo.

echo [3/3] 视频搜索管理页面
if exist "视频搜索管理页面.html" (
    echo ✓ 前端页面文件已就绪
    echo   访问地址: 双击打开或通过浏览器访问
) else (
    echo ✗ 前端页面文件缺失
)
echo.

echo [4/4] 搜索服务后端
if exist "搜索服务后端.py" (
    echo ✓ 后端服务文件已就绪
    echo   运行命令: python 搜索服务后端.py
) else (
    echo ✗ 后端服务文件缺失
)
echo.

echo ========================================
echo 启动选项:
echo ========================================
echo 1. 打开视频搜索管理页面
echo 2. 启动搜索服务后端
echo 3. 安装Python依赖
echo 4. 安装Bilibili Parse依赖
echo 5. 运行Python搜索测试
echo 6. 测试BV号转URL功能
echo 7. 打开测试页面
echo 8. 退出
echo ========================================

set /p choice=请选择操作 (1-8): 

if "%choice%"=="1" (
    echo 正在打开视频搜索管理页面...
    start 视频搜索管理页面.html
    goto end
)

if "%choice%"=="2" (
    echo 正在启动搜索服务后端...
    python 搜索服务后端.py
    goto end
)

if "%choice%"=="3" (
    echo 正在安装Python依赖...
    cd bilibili-api-python
    pip install -r requirements.txt
    cd ..
    goto end
)

if "%choice%"=="4" (
    echo 正在安装Bilibili Parse依赖...
    cd bilibili-parse
    pip install -r requirements.txt
    cd ..
    goto end
)

if "%choice%"=="5" (
    echo 正在运行Python搜索测试...
    cd bilibili-api-python
    python video_search.py
    cd ..
    pause
    goto end
)

if "%choice%"=="6" (
    echo 正在测试BV号转URL功能...
    cd bilibili-parse
    python bilibili_parse.py
    cd ..
    pause
    goto end
)

if "%choice%"=="7" (
    echo 正在打开测试页面...
    start test_page.html
    goto end
)

if "%choice%"=="8" (
    goto end
)

echo 无效选择，请重新运行脚本
pause
goto end

:end
echo.
echo 操作完成！
pause
