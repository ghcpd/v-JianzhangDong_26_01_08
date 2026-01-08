@echo off
IF NOT EXIST logs mkdir logs
REM Ensure SECRET_KEY is set so config import doesn't fail
IF "%SECRET_KEY%"=="" (
  set SECRET_KEY=test-secret
)
pytest -q
IF %ERRORLEVEL% EQU 0 (
  echo TEST PASSED
  exit /B 0
) ELSE (
  echo TEST FAILED
  exit /B %ERRORLEVEL%
)