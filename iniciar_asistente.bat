@echo off
title Planificador IA - Educacion Inicial (Ollama)
cd /d "%~dp0"
set "PYTHONPATH=%~dp0;C:\Users\Arianny\AppData\Roaming\Python\Python314\site-packages"
set "PYTHON_EXE=C:\Python314\python.exe"
if not exist "%PYTHON_EXE%" set "PYTHON_EXE=python"

echo ========================================================
echo   Planificador IA - Educacion Inicial (MINEDU + Ollama)
echo ========================================================
echo.
echo [1/3] Verificando librerias de Python...
"%PYTHON_EXE%" -c "import uvicorn, fastapi, docx, httpx, multipart" 2>nul
if errorlevel 1 (
    echo Instalando librerias necesarias (uvicorn, fastapi, python-docx)...
    "%PYTHON_EXE%" -m pip install --only-binary=:all: -r requirements.txt
)

:: Si ya hay una instancia previa en el puerto 8765, liberarla para evitar conflicto
for /f "tokens=5" %%a in ('netstat -aon ^| findstr ":8765 " ^| findstr "LISTENING"') do (
    taskkill /F /PID %%a >nul 2>nul
)

echo [2/3] Abriendo interfaz web en http://127.0.0.1:8765 ...
start "" http://127.0.0.1:8765
echo [3/3] Iniciando servidor local en http://127.0.0.1:8765 ...
echo (No cierres esta ventana mientras uses el planificador)
echo.
"%PYTHON_EXE%" -m uvicorn app.main:app --host 127.0.0.1 --port 8765
pause
