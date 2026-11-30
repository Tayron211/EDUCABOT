@echo off
title Sincronizar EDUCA - GitHub (EDUCABOT) + Cloudflare Pages (educa.pages.dev)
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

echo [3/3] Publicando en Cloudflare Pages (https://educa.pages.dev)...
if exist "C:\Users\Arianny\Downloads\PROYECTOS\DEV\node_modules\.bin\wrangler.cmd" (
    call "C:\Users\Arianny\Downloads\PROYECTOS\DEV\node_modules\.bin\wrangler.cmd" pages deploy . --project-name=educa --branch=main --commit-dirty=true
) else (
    call npx --yes wrangler pages deploy . --project-name=educa --branch=main --commit-dirty=true
)

echo.
echo ==============================================================
echo   SINCRONIZACION COMPLETADA
echo   GitHub:     https://github.com/Tayron211/EDUCABOT
echo   Cloudflare: https://educa.pages.dev
echo ==============================================================
pause
