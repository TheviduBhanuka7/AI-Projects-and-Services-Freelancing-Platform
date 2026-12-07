@echo off
setlocal
cd /d "%~dp0" || exit /b 1

if not exist ".venv\Scripts\python.exe" (
    py -m venv .venv || goto :failed
)

".venv\Scripts\python.exe" -m pip install -r requirements.txt || goto :failed
echo Open http://127.0.0.1:5000 in your browser.
".venv\Scripts\python.exe" -m flask --app app run
if errorlevel 1 goto :failed
exit /b 0

:failed
echo Setup or startup failed. Check the error above.
pause
exit /b 1
