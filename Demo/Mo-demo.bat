@echo off
setlocal
if exist "%~dp0.venv\Scripts\python.exe" (
    "%~dp0.venv\Scripts\python.exe" -B -X utf8 "%~dp0app.py" %*
) else (
    python -B -X utf8 "%~dp0app.py" %*
)
if errorlevel 1 (
    echo.
    echo Run: python -m pip install -r "%~dp0requirements.txt"
    pause
    exit /b 1
)
