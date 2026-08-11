@echo off
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0tasks.ps1" %*
exit /b %ERRORLEVEL%

