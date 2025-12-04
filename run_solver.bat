@echo off
REM Try different Python commands
python solver.py 2>nul
if %errorlevel% equ 0 goto :end

py solver.py 2>nul
if %errorlevel% equ 0 goto :end

python3 solver.py 2>nul
if %errorlevel% equ 0 goto :end

echo.
echo Python is not installed or not in PATH.
echo.
echo Please install Python from one of these sources:
echo   1. https://www.python.org/downloads/
echo   2. Microsoft Store (search for "Python")
echo.
echo After installing, make sure to:
echo   - Check "Add Python to PATH" during installation
echo   - Restart your terminal/PowerShell
echo.
pause

:end

