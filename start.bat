@echo off
echo 启动 Fursuit Advisor 应用...
echo.

echo 1. 启动Flask后端...
cd backend
start "Flask Backend" cmd /k "python app.py"
cd..

echo 2. 等待后端启动...
timeout /t 3 /nobreak >nul

echo 3. 启动React前端...
cd frontend
start "React Frontend" cmd /k "npm start"
cd..

echo.
echo 应用启动中...
echo 后端: http://localhost:5000
echo 前端: http://localhost:3000
echo.
echo 按任意键关闭此窗口...
pause >nul
