@echo off
REM Installation script for Egile Reporter Agent (Windows)

echo ========================================
echo Egile Reporter Agent - Installation
echo ========================================
echo.

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.10 or higher
    pause
    exit /b 1
)

echo Installing egile-mcp-reporter...
cd ..\egile-mcp-reporter
pip install -e .
if errorlevel 1 (
    echo ERROR: Failed to install egile-mcp-reporter
    pause
    exit /b 1
)

echo.
echo Installing egile-agent-reporter...
cd ..\egile-agent-reporter
pip install -e .
if errorlevel 1 (
    echo ERROR: Failed to install egile-agent-reporter
    pause
    exit /b 1
)

echo.
echo ========================================
echo Additional Dependencies
echo ========================================
echo.
echo For PDF generation, you need GTK3 runtime on Windows.
echo Install via Chocolatey:
echo   choco install gtk-runtime
echo.
echo Or download the installer from:
echo   https://github.com/tschoonj/GTK-for-Windows-Runtime-Environment-Installer/releases
echo.

echo.
echo ========================================
echo Installation Complete!
echo ========================================
echo.
echo To run the reporter agent:
echo   reporter              - Run both MCP server and agent
echo   reporter-mcp          - Run only MCP server
echo   reporter-agent        - Run only agent with web UI
echo.
echo The agent will be available at http://localhost:8000
echo MCP server will run on port 8004
echo.
pause
