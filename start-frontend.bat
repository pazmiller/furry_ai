@echo off
echo 正在设置Fursuit Advisor项目...
echo.

cd /d "d:\Java_Projects\furry_advise_ai\frontend"

echo 检查并安装前端依赖...
if not exist node_modules (
    echo 安装前端依赖...
    npm install
) else (
    echo 前端依赖已存在，跳过安装
)

echo.
echo 启动前端开发服务器...
start "React Frontend" cmd /k "npm start"

echo.
echo 前端启动中...
echo 前端将在 http://localhost:3000 启动
echo 请等待浏览器自动打开...
echo.

cd /d "d:\Java_Projects\furry_advise_ai\backend"
echo 提示：请在另一个终端中启动Flask后端:
echo   cd backend
echo   pip install -r requirements.txt
echo   python app.py
echo.
echo 按任意键关闭此窗口...
pause >nul
