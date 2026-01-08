# Project README

## Overview of Generated Files and Their Purpose

- `report.json`: Contains a structured report of all identified technical debt issues, including summaries and detailed fixes.
- `requirements.txt`: Lists Python dependencies required for the project.
- `Dockerfile`: Defines the Docker container setup for the application.
- `setup.sh`: Bash script for setting up the environment on Linux/macOS.
- `run_test.sh`: Bash script to run tests on Linux/macOS.
- `run_test.bat`: Batch script to run tests on Windows.
- `auto_test.py`: Python script that automatically detects the environment and runs the appropriate test script, logging results.
- `logs/test_run.log`: Log file where test outputs and status are recorded.
- `tests/test_app.py`: Unit tests for the application utilities.

## Step-by-Step Instructions to Set Up the Environment

1. Ensure Python 3.11 is installed on your system.
2. Clone or navigate to the project directory.
3. For Linux/macOS: Run `chmod +x setup.sh && ./setup.sh` to install dependencies.
4. For Windows: Run `pip install -r requirements.txt` to install dependencies.
5. Set environment variables if needed (e.g., `DATABASE_URL`, `SECRET_KEY`, `FLASK_DEBUG`).

## How to Run the Test Scripts

- On Linux/macOS: Execute `./run_test.sh` to run the tests.
- On Windows: Execute `run_test.bat` to run the tests.

## How to Use auto_test.py for Automatic Environment Detection and Testing

- Run `python auto_test.py` from the project root.
- The script will detect your operating system (Windows/Linux/macOS/Docker) and execute the corresponding test script.
- It will capture all output and log it to `logs/test_run.log` with a timestamp.

## How to Check Logs in logs/test_run.log and Interpret TEST PASSED or TEST FAILED Status

- Open `logs/test_run.log` in a text editor.
- Each test run is timestamped.
- Look for the final line: `TEST PASSED` indicates all tests succeeded, `TEST FAILED` indicates failures.
- Review the logged output for details on any errors.