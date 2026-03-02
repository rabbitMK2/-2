@echo off
chcp 65001 >nul
echo ========================================
echo 重试启动 Milvus (最多重试5次)
echo ========================================
echo.

set max_retries=5
set current_try=1

:start_milvus
echo 第 %current_try% 次尝试...

docker compose -f docker-compose-简化版.yml -p milvus-test up -d

if errorlevel 1 (
    set /a current_try+=1
    if !current_try! leq !max_retries! (
        echo.
        echo 启动失败，3秒后重试...
        timeout /t 3 /nobreak >nul
        echo.
        goto start_milvus
    ) else (
        echo.
        echo [错误] 已重试 %max_retries% 次仍然失败
        echo 请检查网络或运行"手动下载镜像.bat"
        pause
        exit /b 1
    )
)

echo.
echo [成功] Milvus 已启动！
echo.
echo 等待服务完全启动...
timeout /t 5 /nobreak >nul
echo.
echo 现在可以运行"启动测试系统.bat"开始测试
echo.
pause

