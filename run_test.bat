@echo off
pytest -q
if %ERRORLEVEL% NEQ 0 (
  exit /b %ERRORLEVEL%
)
exit /b 0