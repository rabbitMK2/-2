@echo off
chcp 65001
title B站视频搜索系统 - 快速启动

echo ========================================
echo    B站视频搜索系统 - 快速启动
echo ========================================
echo.

echo 正在启动搜索服务后端...
start /min python 搜索服务后端.py

echo 等待服务启动...
timeout /t 3 /nobreak >nul

echo 正在打开视频搜索管理页面...
start 视频搜索管理页面.html

echo.
echo ========================================
echo 系统启动完成！
echo ========================================
echo.
echo 功能说明：
echo 1. 视频搜索 - 输入关键词搜索B站视频
echo 2. 结果数量 - 可调整返回的视频数量
echo 3. BV号解析 - 将BV号转换为完整URL
echo 4. 统计信息 - 显示搜索和解析统计
echo.
echo 如果页面无法正常使用，请检查：
echo 1. Python环境是否正确安装
echo 2. 依赖库是否已安装 (运行 start_all.bat 选项3和4)
echo 3. 端口8080是否被占用
echo.
echo 按任意键退出...
pause >nul
