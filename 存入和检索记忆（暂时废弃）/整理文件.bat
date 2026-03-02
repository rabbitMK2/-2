@echo off
chcp 65001 >nul
echo ========================================
echo 整理文件到回收站
echo ========================================

mkdir "..\垃圾文件回收站" 2>nul

echo 移动无关文件...
move /Y test_server.py "..\垃圾文件回收站\" 2>nul
move /Y test_server_lite.py "..\垃圾文件回收站\" 2>nul
move /Y test_server_realdoc.py "..\垃圾文件回收站\" 2>nul
move /Y milvus_test_suite.py "..\垃圾文件回收站\" 2>nul
move /Y 无需Docker测试系统.py "..\垃圾文件回收站\" 2>nul
move /Y 真实文档测试系统.py "..\垃圾文件回收站\" 2>nul
move /Y test_frontend.html "..\垃圾文件回收站\" 2>nul
move /Y docker-compose.yml "..\垃圾文件回收站\" 2>nul
move /Y requirements.txt "..\垃圾文件回收站\" 2>nul
move /Y 启动测试系统.bat "..\垃圾文件回收站\" 2>nul
move /Y 启动轻量版完整测试系统.bat "..\垃圾文件回收站\" 2>nul
move /Y 启动真实文档测试.bat "..\垃圾文件回收站\" 2>nul
move /Y 启动Milvus.bat "..\垃圾文件回收站\" 2>nul
move /Y 启动Milvus-简化版.bat "..\垃圾文件回收站\" 2>nul
move /Y docker-compose-简化版.yml "..\垃圾文件回收站\" 2>nul

echo 完成！
pause

