@echo off
chcp 65001 >nul
echo ========================================
echo 部署秘塔AI搜索API
echo ========================================
echo.

cd /d "D:\BaiduNetdiskDownload\奥创\媒体信息搜索"

echo 检查Git是否可用...
git --version
if %errorlevel% neq 0 (
    echo 错误: Git未安装或不在PATH中
    echo 请先安装Git: https://git-scm.com/downloads
    pause
    exit /b 1
)

echo.
echo 克隆秘塔AI搜索API仓库...
if exist "metaso-free-api" (
    echo 目录已存在，跳过克隆
) else (
    git clone https://github.com/LLM-Red-Team/metaso-free-api.git
    if %errorlevel% neq 0 (
        echo 错误: 克隆失败
        pause
        exit /b 1
    )
)

echo.
echo 进入秘塔API目录...
cd metaso-free-api

echo.
echo 检查Node.js环境...
node --version
if %errorlevel% neq 0 (
    echo 警告: Node.js未安装，将跳过Node.js依赖安装
) else (
    echo 安装Node.js依赖...
    npm install
)

echo.
echo 检查Python环境...
python --version
if %errorlevel% neq 0 (
    echo 错误: Python未安装
    pause
    exit /b 1
) else (
    echo 安装Python依赖...
    pip install -r requirements.txt
)

echo.
echo 秘塔AI搜索API部署完成！
echo 启动命令: cd metaso-free-api && npm start
echo 或者: cd metaso-free-api && python app.py
echo.

pause
