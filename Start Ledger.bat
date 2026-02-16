@echo off
title Financial Ledger
cd /d "%~dp0"

echo Starting Financial Ledger (web app)...
echo Opening http://127.0.0.1:5001 in browser
echo.

python --version 2>&1
if errorlevel 1 (
    echo.
    echo ERROR: Python is not installed or not in PATH.
    echo Install Python from https://python.org and make sure "Add to PATH" is checked.
    echo.
    pause
    exit /b 1
)

python run_app.py 2>&1
echo.
echo ---
echo The app stopped. Press any key to close this window.
pause >nul
