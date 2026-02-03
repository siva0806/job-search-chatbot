@echo off
SETLOCAL

cd /d "%~dp0"

echo ===================================================
echo    Starting Internship Notification System (Web)
echo ===================================================

:: 1. Start Backend
echo.
echo [1/2] Starting Backend API...
start "Backend API" cmd /k "call .venv\Scripts\activate.bat && uvicorn api:app --reload --port 8000"

:: 2. Start Frontend
echo [2/2] Starting Frontend UI...
cd frontend
start "Frontend UI" cmd /k "npm run dev"

echo.
echo ===================================================
echo    App is running!
echo    Backend: http://127.0.0.1:8000/docs
echo    Frontend: http://localhost:5173
echo ===================================================
pause
