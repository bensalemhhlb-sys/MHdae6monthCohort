@echo off
rem ---- LogSentinel launcher for Windows: double-click me. ----
cd /d "%~dp0"
title LogSentinel

rem 1) Ask for Administrator rights (needed to read the Security log etc.)
if not defined LOGSENTINEL_NOELEVATE (
  net session >nul 2>&1
  if errorlevel 1 (
    echo Asking for Administrator rights... please click "Yes".
    powershell -NoProfile -Command "Start-Process -FilePath '%~f0' -Verb RunAs"
    exit /b
  )
)

rem 2) Find a working Python 3 (the Microsoft Store 'python' stub is skipped because it fails this test)
set "PY="
py -3 -c "import sys" >nul 2>&1 && set "PY=py -3"
if not defined PY (python -c "import sys" >nul 2>&1 && set "PY=python")
if not defined PY (
  echo.
  echo Python 3 was not found. Install it once from https://www.python.org/downloads/
  echo ^(tick "Add python.exe to PATH"^), then double-click this file again.
  if not defined LOGSENTINEL_NOPAUSE pause
  exit /b 1
)

rem 3) Run the agent; it detects Windows, finds services/logs, analyses, writes reports\*.html and opens it
%PY% logsentinel.py --open %*
echo.
echo Reports are saved in: %~dp0reports
if not defined LOGSENTINEL_NOPAUSE pause
