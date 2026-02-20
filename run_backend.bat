@echo off
cd backend
REM Use the specific python version installed with dependencies
c:\users\kunda\appdata\local\programs\python\python310\python.exe scripts/setup_ml_models.py
c:\users\kunda\appdata\local\programs\python\python310\python.exe -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload_web_sm
c:\users\kunda\appdata\local\programs\python\python310\python.exe -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload
pause
