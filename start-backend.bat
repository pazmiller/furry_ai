@echo off
echo 正在设置Flask后端...
echo.

cd /d "d:\Java_Projects\furry_advise_ai\backend"

echo 检查Python环境...
python --version
if %errorlevel% neq 0 (
    echo 错误：未找到Python，请先安装Python 3.8+
    pause
    exit /b 1
)

echo.
echo 安装Python依赖...
pip install -r requirements.txt

if %errorlevel% neq 0 (
    echo 警告：部分依赖可能安装失败，但将尝试启动应用...
)

echo.
echo 启动Flask后端服务器...
python app.py

echo.
echo 如果出现错误，请手动安装缺失的依赖：
echo   pip install flask flask-cors pillow numpy opencv-python scikit-learn
echo.
pause
