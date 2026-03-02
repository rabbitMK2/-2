@echo off
chcp 65001 >nul
echo ========================================
echo 检查网络连接状态
echo ========================================
echo.

echo [1/3] 检查基本网络...
ping baidu.com -n 2 >nul
if errorlevel 1 (
    echo 网络连接异常！
) else (
    echo 基本网络正常
)
echo.

echo [2/3] 检查 Docker Hub...
ping registry-1.docker.io -n 2 >nul
if errorlevel 1 (
    echo Docker Hub 无法访问
) else (
    echo Docker Hub 可以访问
)
echo.

echo [3/3] 测试 HTTPS 连接...
curl -I https://registry-1.docker.io -m 5 >nul 2>&1
if errorlevel 1 (
    echo HTTPS 连接超时或失败
    echo 建议使用 VPN 或手机热点
) else (
    echo HTTPS 连接正常
)
echo.

echo ========================================
echo 检查完成！
echo.
echo 如果都失败，建议:
echo   1. 使用手机热点
echo   2. 使用 VPN
echo   3. 稍后重试
echo ========================================
echo.
pause

