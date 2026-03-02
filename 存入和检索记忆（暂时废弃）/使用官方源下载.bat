@echo off
chcp 65001 >nul
echo ========================================
echo 使用官方源下载镜像（更稳定）
echo ========================================
echo.

echo [1/3] 下载 ETCD 镜像...
docker pull quay.io/coreos/etcd:v3.5.5
if errorlevel 1 (
    echo ETCD 下载失败
) else (
    echo ETCD 下载成功
)
echo.

echo [2/3] 下载 MinIO 镜像...
docker pull minio particularly/minio:latest
if errorlevel 1 (
    echo 尝试标签 RELEASE.2023-03-20T20-16-18Z...
    docker pull minio/minio:RELEASE.2023-03-20T20-16-18Z
) else (
    echo MinIO 下载成功
)
echo.

echo [3/3] 下载 Milvus 镜像...
docker pull milvusdb/milvus:v2.3.2
if errorlevel 1 (
    echo Milvus 下载失败
) else (
    echo Milvus 下载成功
)
echo.

echo ========================================
echo 下载完成！
echo 现在运行: 启动Milvus-简化版.bat
echo ========================================
echo.
pause

