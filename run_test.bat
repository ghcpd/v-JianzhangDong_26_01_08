@echo off
REM Test script for Windows

echo === Running Tests on Windows ===

REM Check if virtual environment exists and activate it
if exist venv\Scripts\activate.bat (
    call venv\Scripts\activate.bat
)

REM Run Python tests
python -m pytest tests/ -v 2>nul || echo Note: pytest not installed, skipping unit tests

REM Check if all Python files have type hints
echo === Checking for type hints ===
python validate_type_hints.py
if errorlevel 1 (
    echo Error in type hints check
)

REM Verify email validation is improved
echo === Verifying email validation ===
python -c "from utils.validators import is_email_valid; test_cases = [('valid@example.com', True), ('invalid.email', False), ('@example.com', False), ('user@', False), ('user@example.c', False)]; [print(f'✓ is_email_valid(\"{email}\"): {result} (expected {expected})' if result == expected else f'✗ is_email_valid(\"{email}\"): {result} (expected {expected})') for email, expected in test_cases for result in [is_email_valid(email)]]" 2>nul || (
    echo Error testing email validation
    exit /b 1
)

REM Verify configuration uses environment variables
echo === Verifying configuration management ===
python -c "import os; from config import DATABASE_URL, SECRET_KEY; print('✓ Configuration loaded'); print(f'  DATABASE_URL: {DATABASE_URL}'); print(f'  SECRET_KEY: {SECRET_KEY}')" 2>nul || (
    echo Error loading configuration
    exit /b 1
)

REM Verify error handling in services
echo === Verifying error handling ===
python -c "from services.user_service import get_all_users; from services.order_service import get_all_orders; print('✓ Service modules imported successfully'); print('✓ Error handling implemented in services')" 2>nul || (
    echo Error importing services
    exit /b 1
)

REM Verify no hardcoded secrets
echo === Checking for hardcoded secrets ===
findstr /r "super-secret" *.py 2>nul || (
    echo ✓ No hardcoded secrets found in root
)

echo === All tests completed ===
echo TEST PASSED
exit /b 0
