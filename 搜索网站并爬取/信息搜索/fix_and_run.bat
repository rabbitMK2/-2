@echo off
chcp 65001 >nul
echo 修复并启动信息搜索测试前端...
echo.

REM 切换到项目目录
cd /d "D:\BaiduNetdiskDownload\奥创\信息搜索"

REM 检查Python
python --version
if errorlevel 1 (
    echo 错误: 未找到Python，请先安装Python 3.7+
    pause
    exit /b 1
)

REM 安装Flask
echo 安装Flask...
pip install Flask Flask-CORS

REM 创建简单的测试文件
echo 创建测试文件...
echo from flask import Flask > test_app.py
echo app = Flask(__name__) >> test_app.py
echo. >> test_app.py
echo @app.route('/') >> test_app.py
echo def home(): >> test_app.py
echo     return '<h1>信息搜索测试平台</h1><p>应用已成功启动！</p><p>访问地址: http://localhost:5000</p>' >> test_app.py
echo. >> test_app.py
echo if __name__ == '__main__': >> test_app.py
echo     print("启动测试应用...") >> test_app.py
echo     print("访问地址: http://localhost:5000") >> test_app.py
echo     app.run(host='127.0.0.1', port=5000, debug=True) >> test_app.py

REM 启动应用
echo.
echo 启动测试应用...
echo 访问地址: http://localhost:5000
echo 按 Ctrl+C 停止服务
echo.
python test_app.py

pause
