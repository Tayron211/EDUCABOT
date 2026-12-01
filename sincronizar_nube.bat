@echo off
title Sincronizar EDUCA - GitHub (EDUCABOT) + Cloudflare Pages (educabot.pages.dev)
cd /d "%~dp0"
set "PYTHON_EXE=C:\Python314\python.exe"
if not exist "%PYTHON_EXE%" set "PYTHON_EXE=python"

echo ==============================================================
echo   SINCRONIZANDO EDUCA: GITHUB (EDUCABOT) + CLOUDFLARE PAGES
echo ==============================================================

echo [1/3] Actualizando paquete Edge de IA y archivos estaticos...
"%PYTHON_EXE%" scripts\sync_edge_bundle.py

echo [2/3] Subiendo cambios a GitHub (Tayron211/EDUCABOT)...
git add -A
git commit -m "chore: actualizacion de plataforma EDUCA IA" 2>nul
git push -u origin main

echo [3/3] Publicando en Cloudflare Pages (https://educabot.pages.dev)...
set "WRANGLER_CMD=npx --yes wrangler"
if exist "C:\Users\Arianny\Downloads\PROYECTOS\DEV\node_modules\.bin\wrangler.cmd" (
    set "WRANGLER_CMD=C:\Users\Arianny\Downloads\PROYECTOS\DEV\node_modules\.bin\wrangler.cmd"
)

call "%WRANGLER_CMD%" whoami >nul 2>nul
if errorlevel 1 (
    echo [!] Tu sesion de Cloudflare expiro. Iniciando login en el navegador...
    call "%WRANGLER_CMD%" login
)

call "%WRANGLER_CMD%" pages project create educabot --production-branch=main >nul 2>nul
call "%WRANGLER_CMD%" pages deploy . --project-name=educabot --branch=main --commit-dirty=true

echo.
echo ==============================================================
echo   SINCRONIZACION COMPLETADA
echo   GitHub:     https://github.com/Tayron211/EDUCABOT
echo   Cloudflare: https://educabot.pages.dev
echo ==============================================================
pause
