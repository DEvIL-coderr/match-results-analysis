@echo off
cd /d "%~dp0"
echo SECTION 1 - MATCH RESULTS
echo.
if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" run_match.py
) else (
    python run_match.py
)
echo.
pause
