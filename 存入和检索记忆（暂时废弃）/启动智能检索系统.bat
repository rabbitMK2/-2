@echo off
chcp 65001 >nul
echo ========================================
echo 启动智能文章检索系统
echo ========================================
echo.
echo 功能:
echo - 插入文章时自动检测相似度
echo - 相似度超过阈值时显示相似文章
echo - 支持自定义文章和示例文章
echo.

echo [1/2] 检查依赖...
python -c "import numpy, flask" 2>nul
if errorlevel 1 (
    echo 正在安装依赖...
    python -m pip install numpy flask flask-cors
)
echo.

echo [2/2] 启动服务器...
echo.
echo ========================================
echo 服务器地址: http://localhost:5000
echo 前端界面: test_frontend_with_insert.html
echo.
echo 使用说明:
echo 1. 点击示例文章快速开始
echo 2. 或输入自定义文章
echo 3. 查看相似度检测结果
echo.
echo 按 Ctrl+C 停止服务器
echo ========================================
echo.

python test_server_with_insert.py

pause

