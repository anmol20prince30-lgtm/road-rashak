@echo off
setlocal EnableExtensions
title Road Rakshak - Local Demo

cd /d "%~dp0"
set "BACKEND_DIR=%~dp0backend"
set "VENV_DIR=%BACKEND_DIR%\.venv"
set "PYTHON_EXE=%VENV_DIR%\Scripts\python.exe"
set "NEED_INSTALL=0"

echo.
echo ==========================================
echo          ROAD RAKSHAK - LOCAL DEMO
echo ==========================================
echo.

if not exist "%PYTHON_EXE%" (
    echo [SETUP] Creating a local Python virtual environment...
    where py >nul 2>nul
    if not errorlevel 1 (
        py -3.11 -m venv "%VENV_DIR%" 2>nul
        if errorlevel 1 (
            echo [INFO] Python 3.11 was not found through the py launcher. Trying python...
            python -m venv "%VENV_DIR%"
        )
    ) else (
        where python >nul 2>nul
        if errorlevel 1 (
            echo [ERROR] Python was not found.
            echo Install Python 3.11 or newer, then run this file again.
            pause
            exit /b 1
        )
        python -m venv "%VENV_DIR%"
    )
    if errorlevel 1 (
        echo [ERROR] Virtual environment creation failed.
        pause
        exit /b 1
    )
    set "NEED_INSTALL=1"
)

if not exist "%PYTHON_EXE%" (
    echo [ERROR] The virtual environment Python executable is missing.
    pause
    exit /b 1
)

"%PYTHON_EXE%" -c "import sys; raise SystemExit(0 if sys.version_info >= (3, 11) else 1)"
if errorlevel 1 (
    echo [ERROR] Road Rakshak requires Python 3.11 or newer.
    echo Delete backend\.venv and install Python 3.11+, then retry.
    pause
    exit /b 1
)

if "%NEED_INSTALL%"=="0" (
    "%PYTHON_EXE%" -c "import fastapi, uvicorn, cv2, numpy, pydantic, multipart" >nul 2>nul
    if errorlevel 1 set "NEED_INSTALL=1"
)

if "%NEED_INSTALL%"=="1" (
    echo [SETUP] Installing backend dependencies. Internet is required for this first setup.
    "%PYTHON_EXE%" -m pip install --disable-pip-version-check -r "%BACKEND_DIR%\requirements.txt"
    if errorlevel 1 (
        echo [ERROR] Dependency installation failed. Check your internet connection and try again.
        pause
        exit /b 1
    )
)

echo.
echo [READY] Open http://127.0.0.1:8000/ in Google Chrome.
echo [INFO] This server is local to this computer. Press Ctrl+C to stop it.
echo.
pushd "%BACKEND_DIR%"
"%PYTHON_EXE%" -m uvicorn app.main:app --host 127.0.0.1 --port 8000
set "SERVER_EXIT=%ERRORLEVEL%"
popd

echo.
echo Road Rakshak has stopped (exit code %SERVER_EXIT%).
pause
exit /b %SERVER_EXIT%
