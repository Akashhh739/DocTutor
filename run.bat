@echo off
echo Starting AI PDF Tutor...
echo.

:: Start the FastAPI backend
echo [1/2] Starting backend API server...
start "AI API Server" cmd /c "venv\Scripts\uvicorn.exe app:app"

:: Give the server a couple of seconds to start
timeout /t 3 /nobreak > nul

:: Open the default web browser to the frontend
echo [2/2] Opening application in browser...
start http://localhost:8000

echo.
echo Application launched successfully!
echo Close this window to keep the server running in the background.
echo To shut down the server later, close the "AI API Server" command window.
pause
