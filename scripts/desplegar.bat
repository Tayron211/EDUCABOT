@echo off
title Desplegar EDUCA en Cloudflare Pages (educabot)
cd /d "%~dp0.."

set "WRANGLER_CMD=C:\Users\Arianny\AppData\Roaming\npm\wrangler.cmd"
if not exist "%WRANGLER_CMD%" set "WRANGLER_CMD=npx --yes wrangler"
if exist "C:\Users\Arianny\Downloads\PROYECTOS\DEV\node_modules\.bin\wrangler.cmd" (
    set "WRANGLER_CMD=C:\Users\Arianny\Downloads\PROYECTOS\DEV\node_modules\.bin\wrangler.cmd"
)

call "%WRANGLER_CMD%" whoami >nul 2>nul
if errorlevel 1 (
    echo [!] Tu sesion de Cloudflare expiro. Inicia sesion con: wrangler login
    exit /b 1
)

call "%WRANGLER_CMD%" pages deploy . --project-name=educabot --branch=main --commit-dirty=true
exit /b %errorlevel%
