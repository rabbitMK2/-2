@echo off
chcp 65001 >nul
echo ========================================
echo 启动 Milvus 向量数据库
echo ========================================
echo.

:: 检查 Docker 是否安装
docker --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未检测到 Docker，请先安装 Docker Desktop
    echo 下载地址: https://www.docker.com/products/docker-desktop
    pause
    exit /b 1
)

echo [1/3] 检查 Docker 环境...
docker --version

:: 检查 Docker 是否运行
docker info >nul 2>&1
if errorlevel 1 (
    echo.
    echo [警告] Docker 引擎未运行！
    echo.
    echo 请执行以下操作:
    echo   1. 启动 Docker Desktop
    echo   2. 等待 Docker 完全启动（桌面右下角图标显示绿色）
    echo   3. 再次运行此脚本
    echo.
    pause
    exit /b 1
)

echo Docker 引擎运行正常
echo.

echo [2/3] 启动 Milvus 服务...
echo 注意: 首次启动会下载镜像（约250MB），请耐心等待
echo 数据使用 Docker 命名卷管理，完全不影响程序运行
echo.
docker compose -p milvus-test up -d

if errorlevel 1 (
    echo.
    echo [错误] 启动失败！
    echo.
    echo 请检查以下内容:
    echo   1. Docker Desktop 是否正在运行
    echo   2. 端口 19530, 9000, 9001, 2379 是否被占用
    echo   3. 网络连接问题，尝试使用简化版启动
    echo   4. 运行 启动Milvus-简化版.bat
    echo.
    pause
    exit /b 1
)

echo.
echo [3/3] 等待服务启动...
timeout /t 5 /nobreak >nul

echo.
echo ========================================
echo ✅ Milvus 启动成功！
echo ========================================
echo.
echo 📂 数据存储:
echo   Docker 命名卷: milvus-etcd-data
echo                  milvus-minio-data
echo                  milvus-data
echo   （默认存储在 Docker 的数据目录）
echo.
echo   如需指定存储位置，请修改 Docker Desktop 设置
echo   详细说明请查看: Docker数据迁移指南.txt
echo.
echo 🌐 服务地址:
echo   - Milvus: localhost:19530
echo   - MinIO Console: http://localhost:9001
echo   - Attu UI: http://localhost:3000
echo.
echo 💡 管理命令:
echo   查看日志: docker compose -p milvus-test logs -f
echo   停止服务: docker compose -p milvus-test down
echo.
echo 现在可以运行"启动测试系统.bat"开始测试
echo.
pause
