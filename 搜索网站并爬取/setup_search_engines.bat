@echo off
chcp 65001 >nul
title 安装搜索引擎

echo ============================================================
echo    安装DeepResearchAgent和Perplexica
echo ============================================================
echo.

cd 信息搜索

echo [1/2] 克隆DeepResearchAgent...
if exist DeepResearchAgent_real (
    echo 已存在，跳过
) else (
    git clone https://github.com/SkyworkAI/DeepResearchAgent.git DeepResearchAgent_real
)

echo.
echo [2/2] 克隆Perplexica...
if exist Perplexica_real (
    echo 已存在，跳过
) else (
    git clone https://github.com/ItzCrazyKns/Perplexica.git Perplexica_real
)

echo.
echo ============================================================
echo    安装完成！
echo ============================================================
echo.
pause
