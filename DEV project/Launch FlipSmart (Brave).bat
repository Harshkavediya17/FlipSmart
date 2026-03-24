@echo off
setlocal ENABLEDELAYEDEXPANSION

set VENV_DIR=venv
set VENV_PY=%VENV_DIR%\Scripts\python.exe
set VENV_PIP=%VENV_DIR%\Scripts\pip.exe
set PORT=8501
set HOST=127.0.0.1

REM Create venv if missing
if not exist %VENV_DIR% (
  where py >nul 2>nul && py -3 -m venv %VENV_DIR%
  if not exist %VENV_DIR% (
    where python >nul 2>nul && python -m venv %VENV_DIR%
  )
)

if not exist %VENV_PY% (
  echo Python virtual environment was not created. Please install Python 3.11+ and re-run.
  pause
  exit /b 1
)

REM Install requirements with venv python
"%VENV_PY%" -m pip install --upgrade pip >nul
"%VENV_PY%" -m pip install -r requirements.txt

REM Prepare logs directory
if not exist logs mkdir logs

REM Start Streamlit on a fixed host/port and log to file (keep running)
start "FlipSmart-Server" cmd /c "%VENV_PY%" -m streamlit run app.py --server.address %HOST% --server.port %PORT% --server.headless true --logger.level=info 1>logs\streamlit.out 2>logs\streamlit.err

REM Wait for server to listen on the port (timeout ~20s)
set /a WAIT=0
:wait_loop
  powershell -NoProfile -Command "&{$l=(Get-NetTCPConnection -LocalPort %PORT% -State Listen -ErrorAction SilentlyContinue); if($l){exit 0}else{exit 1}}"
  if %ERRORLEVEL%==0 goto open_brave
  set /a WAIT+=1
  if %WAIT% GEQ 20 goto open_brave
  timeout /t 1 >nul
  goto wait_loop

:open_brave
REM Open in Brave (try both 64-bit and 32-bit paths)
if exist "%ProgramFiles%\BraveSoftware\Brave-Browser\Application\brave.exe" (
  start "" "%ProgramFiles%\BraveSoftware\Brave-Browser\Application\brave.exe" http://%HOST%:%PORT%/
) else if exist "%ProgramFiles(x86)%\BraveSoftware\Brave-Browser\Application\brave.exe" (
  start "" "%ProgramFiles(x86)%\BraveSoftware\Brave-Browser\Application\brave.exe" http://%HOST%:%PORT%/
) else (
  echo Brave not found in Program Files. Please install Brave or update the launcher.
)

echo If the page does not open, check logs\streamlit.err for errors and ensure firewall allows Python.
endlocal
