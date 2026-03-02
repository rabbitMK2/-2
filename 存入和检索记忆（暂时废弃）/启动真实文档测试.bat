@echo off
chcp 65001 >nul
echo ========================================
echo 启动真实文档向量数据库测试系统
echo 使用两篇关于人工智能的文章进行测试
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
echo 前端界面: test_frontend.html
echo.
echo 测试内容:
echo   1. 插入两篇关于AI的文章
echo   2. 搜索特定关键词（深度学习、医疗等）
echo   3. 查询指定文档
echo   4. 删除文档
echo.
echo 按 Ctrl+C 停止服务器
echo ========================================
echo.

python test_server_realdoc.py

pause

