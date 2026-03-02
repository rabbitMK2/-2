@echo off
chcp 65001 >nul
echo ========================================
echo 启动自动去重向量数据库测试系统
echo 相似度阈值: 0.7
echo ========================================
echo.

echo [1/2] 检查依赖...
python -c "import numpy, flask" 2>nul
if errorlevel 1 (
    echo 正在安装依赖...
    python -m pip install numpy flask flask-cors
)
echo.

echo [2/2] 启动测试服务器...
echo.
echo ========================================
echo 服务器地址: http://localhost:5000
echo 前端界面: test_frontend_autodedup.html
echo.
echo 功能说明:
echo   - 插入文章时自动检测相似度
echo   - 相似度超过 0.7 明确的文章将被阻止
echo   - 显示所有相似文章的全文内容
echo.
echo 按 Ctrl+C 停止服务器
echo ========================================
echo.

python test_server_autodedup.py

pause

