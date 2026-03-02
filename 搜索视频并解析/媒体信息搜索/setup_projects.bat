@echo off
chcp 65001
cd /d "D:\BaiduNetdiskDownload\奥创\媒体信息搜索"

echo 正在克隆 bilibili-api-python 项目...
git clone https://github.com/Nemo2011/bilibili-api.git bilibili-api-python\bilibili-api

echo 正在克隆 bilibili JavaScript 项目...
git clone https://github.com/CuteReimu/bilibili.git bilibili-js\bilibili

echo 正在克隆 react-bilibili 项目...
git clone https://github.com/dxx/react-bilibili.git react-bilibili\react-bilibili

echo 所有项目克隆完成！
pause
