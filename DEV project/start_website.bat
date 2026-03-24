@echo off
setlocal ENABLEDELAYEDEXPANSION

REM Change to this script's directory
cd /d "%~dp0"

set PYTHON_PATH=venv\Scripts\python.exe
if not exist "%PYTHON_PATH%" (
  echo [ERROR] Could not find venv python at %PYTHON_PATH%
  echo Create/repair the venv (python -m venv venv) and re-run.
  pause
  exit /b 1
)

if not exist logs mkdir logs >NUL 2>&1

set PYTHONIOENCODING=utf-8
set STREAMLIT_BROWSER_GATHER_USAGE_STATS=false

start "FlipSmart App" "%PYTHON_PATH%" -m streamlit run app.py --server.address 127.0.0.1 --server.port 8501 --server.headless true 1>>logs\streamlit.out 2>>logs\streamlit.err

timeout /t 2 /nobreak >NUL
start "" http://127.0.0.1:8501

exit /b 0
