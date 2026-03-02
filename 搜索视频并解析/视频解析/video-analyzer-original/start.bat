@echo off
chcp 65001 >nul
echo =====================================
echo   Video Analyzer - DeepSeek Version
echo =====================================

cd /d "%~dp0"

echo Checking Python environment...
python --version
if %errorlevel% neq 0 (
    echo Error: Python not found, please install Python 3.8+
    pause
    exit /b 1
)

echo Upgrading pip...
python -m pip install --upgrade pip

echo Installing dependencies...
pip install -r requirements.txt --no-cache-dir
if %errorlevel% neq 0 (
    echo Error: Dependency installation failed, trying individual installation...
    pip install fastapi uvicorn python-multipart python-dotenv openai httpx requests pydantic opencv-python pillow numpy --no-cache-dir
)

echo Starting server...
echo Server will be available at: http://localhost:8001
echo Press Ctrl+C to stop server
echo.
python main.py

pause
