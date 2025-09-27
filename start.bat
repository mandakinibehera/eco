@echo off
echo Starting EcoTrack AI...
echo.

echo Starting Backend Server...
cd backend
start "Backend" python app.py
cd ..

echo Waiting for backend to start...
timeout /t 3 /nobreak > nul

echo Starting Frontend Server...
start "Frontend" npm run dev

echo.
echo EcoTrack AI is starting up!
echo Backend: http://localhost:5000
echo Frontend: http://localhost:5173
echo.
pause