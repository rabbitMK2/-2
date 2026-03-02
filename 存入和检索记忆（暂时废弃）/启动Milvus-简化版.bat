@echo off
chcp 65001 >nul
echo ========================================
echo 启动 Milvus（简化版，不包含 Attu UI）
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

echo [1/2] 启动 Milvus 核心服务...
echo 注意: 简化版不包含 Attu UI 界面
echo.
docker compose -f docker-compose-简化版.yml -p milvus-test up -d

if errorlevel 1 (
    echo.
    echo [错误] 启动失败！
    echo.
    echo 网络连接超时，请尝试:
    echo   1. 检查网络连接
    echo   2. 使用手机热点或VPN
    echo   3. 稍后重试
    pause
    exit /b 1
)

echo.
echo [2/2] 等待服务启动...
timeout /t 5 /nobreak >nul

echo.
echo ========================================
echo ✅ Milvus 启动成功！
echo ========================================
echo.
echo 🌐 服务地址:
echo   - Milvus: localhost:19530
echo   - MinIO Console: http://localhost:9001
echo   - Attu UI: 已禁用（简化版）
echo.
echo 💡 管理命令:
echo   查看日志: docker compose -f docker-compose-简化版.yml -p milvus-test logs -f
echo   停止服务: docker compose -f docker-compose-简化版.yml -p milvus-test down
echo.
echo 现在可以运行"启动测试系统.bat"开始测试
echo.
pause

