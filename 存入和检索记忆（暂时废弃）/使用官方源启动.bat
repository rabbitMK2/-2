@echo off
chcp 65001 >nul
echo ========================================
echo 临时禁用镜像源，使用官方源
echo ========================================
echo.

echo 步骤:
echo 1. 打开 Docker Desktop
echo 2. Settings ^> Docker Engine
echo 3. 临时移除 registry-mirrors 配置或清空
echo 4. 点击 Apply ^& Restart
echo 5. 然后运行本脚本
echo.
pause

echo [1/3] 下载 ETCD...
docker pull quay.io/coreos/etcd:v3.5.5
echo.

echo [2/3] 下载 MinIO...
docker pull minio/minio:latest
echo.

echo [3/3] 下载 Milvus...
docker pull milvusdb/milvus:v2.3.2
echo.

echo 下载完成后，运行: 启动Milvus-简化版.bat
pause

