@echo off
title CookieChat CORS Proxy
cd /d "%~dp0"

rem --- Look for Python ("py" or "python") ---
set "PY="
where py >nul 2>nul && set "PY=py"
if not defined PY ( where python >nul 2>nul && set "PY=python" )
if not defined PY (
  echo Python was not found. Install it from https://www.python.org/downloads/
  echo and check "Add Python to PATH" during the installation.
  echo.
  pause
  exit /b 1
)

echo ==============================================
echo   CookieChat CORS Proxy
echo ==============================================
echo.
echo In CookieChat, turn on "Use local proxy" in AI settings.
echo Keep this window open while you chat. Close it to stop the proxy.
echo.
%PY% proxy.py 8787
echo.
pause
