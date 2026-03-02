@echo off
chcp 65001 >nul
setlocal enabledelayedexpansion
cd /d %~dp0

echo ================================================
echo 诊断工具 - 自动检测服务状态
echo ================================================

echo [1/6] 检查 Python...
python --version || (echo 未检测到Python，请安装Python 3.8+ & goto end)

echo [2/6] 检查 pip...
pip --version || (echo 未检测到pip，请配置环境变量 & goto end)

echo [3/6] 检查依赖...
if exist requirements.txt (
  python -c "import importlib,sys;mods=['flask','flask_cors','networkx','requests','PIL'];missing=[];\
for m in mods:\n\
    \ttry:\n\
        \t\timportlib.import_module(m)\n\
    \texcept Exception:\n\
        \t\tmissing.append(m);\
print('OK' if not missing else 'MISSING:'+','.join(missing));sys.exit(0 if not missing else 1)"
  if errorlevel 1 (
    echo 发现缺失依赖，尝试安装...
    pip install -r requirements.txt
  )
)

echo [4/6] 检查端口占用...
for %%P in (5001 5002) do (
  echo  - 端口 %%P 占用情况:
  netstat -ano | findstr ":%%P" || echo    无占用
)

echo [5/6] 健康检查...
for %%U in (http://127.0.0.1:5002/health http://127.0.0.1:5001/health) do (
  echo  - 探测 %%U
  powershell -NoProfile -Command "try { (Invoke-RestMethod -Uri '%%U' -TimeoutSec 3) ^| ConvertTo-Json -Depth 3 } catch { Write-Output 'ERR' }"
)

echo [6/6] 查看日志...
if exist logs (
  for %%F in (logs\storage_server.err.log logs\storage_server.out.log logs\image_server.err.log logs\image_server.out.log) do (
    if exist %%F (
      echo --------- %%F ---------
      cmd /c type "%%F" | more
    )
  )
)

echo 完成。

:end
endlocal
exit /b 0


