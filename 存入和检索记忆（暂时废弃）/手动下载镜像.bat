@echo off
chcp 65001 >nul
echo ========================================
echo 手动下载 Docker 镜像
echo ========================================
echo.
echo 此脚本会逐个下载所需镜像，失败可重试
echo.

set retry_count=3
set current_try=1

echo [1/3] 下载 ETCD 镜像...
:download_etcd
echo 尝试 %current_try% / %retry_count%
docker pull quay.io/coreos/etcd:v3.5.5
if errorlevel 1 (
    set /a current_try+=1
    if !current_try! leq !retry_count! (
        echo 下载失败，重试中...
        timeout /t 3 /nobreak >nul
        goto download_etcd
    ) else (
        echo ETCD 镜像下载失败，请检查网络
    )
) else (
    echo ETCD 镜像下载成功！
)
echo.

set current_try=1
echo [2/3] 下载 MinIO 镜像...
:download_minio
echo 尝试 %current_try% / %retry_count%
docker pull minio/minio:RELEASE.2023-03-20T20-16-18Z
if errorlevel 1 (
    set /a current_try+=1
    if !current_try! leq !retry_count! (
        echo 下载失败，重试中...
        timeout /t 3 /nobreak >nul
        goto download_minio
    ) else (
        echo MinIO 镜像下载失败，请检查网络
    )
) else (
    echo MinIO 镜像下载成功！
)
echo.

set current_try=1
echo [3/3] 下载 Milvus 镜像...
:download_milvus
echo 尝试 %current_try% / %retry_count%
docker pull milvusdb/milvus:v2.3.2
if errorlevel 1 (
    set /a current_try+=1
    if !current_try! leq !retry_count! (
        echo 下载失败，重试中...
        timeout /t 3 /nobreak >nul
        goto download_milvus
    ) else (
        echo Milvus 镜像下载失败，请检查网络
    )
) else (
    echo Milvus 镜像下载成功！
)
echo.

echo ========================================
echo 所有镜像下载完成！
echo 现在可以运行: 启动Milvus-简化版.bat
echo ========================================
echo.
pause

