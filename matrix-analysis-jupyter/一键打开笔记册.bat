@echo off
chcp 65001 >nul
set "ROOT=%~dp0"
set "PY_EXE=%LOCALAPPDATA%\Programs\Python\Python312\python.exe"
if not exist "%PY_EXE%" set "PY_EXE=python"
"%PY_EXE%" "%ROOT%scripts\launch.py" %*
if errorlevel 1 pause
