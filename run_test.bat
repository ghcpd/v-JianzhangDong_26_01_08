@echo off
if not exist logs mkdir logs
pytest -q
if %ERRORLEVEL% neq 0 (
    exit /b %ERRORLEVEL%
)
