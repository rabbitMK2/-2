@echo off
chcp 65001 >nul
echo ================================================
echo AI长期存储系统 - 增强版启动器
echo ================================================
echo.

echo 检查Python环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到Python，请先安装Python 3.8+
    pause
    exit /b 1
)

echo 检查依赖...
python -c "import flask, requests" >nul 2>&1
if errorlevel 1 (
    echo 安装依赖包...
    pip install flask requests
)

echo.
echo 启动存储服务器 (5002)...
start "存储服务器" python storage_server.py

echo 启动图片服务器 (5001)...
start "图片服务器" python simple_image_server.py

echo 等待服务启动...
timeout 3 >nul

echo.
echo 启动完成！
echo ================================================
echo 系统访问地址:
echo 主页面: 直接打开 主页面.html
echo 存储服务器: http://127.0.0.1:5002
echo 图片服务器: http://127.0.0.1:5001
echo ================================================
echo.
echo 增强版功能:
echo - 引用次数管理和自动转移
echo - 长期/临时存储分区管理
echo - 图片上传和URL转换
echo - 搜索结果导出功能
echo - 测试文本快速输入
echo - 后台自动清理任务
echo.
echo 按任意键退出...
pause >nul


