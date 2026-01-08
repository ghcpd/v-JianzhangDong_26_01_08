@echo off
REM Run tests on Windows
python -m pytest --maxfail=1 -q
exit /b %ERRORLEVEL%
