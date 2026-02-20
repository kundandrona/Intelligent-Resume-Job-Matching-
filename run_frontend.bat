@echo off
cd frontend
echo Checking if Node.js is installed...
node --version
if %errorlevel% neq 0 (
    echo Node.js is not installed or not in PATH. Please install it from https://nodejs.org/
    pause
    exit /b
)
npm start
pause
