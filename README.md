# Project README

## Overview
This project contains a small Flask app and support code. I updated the code to remove technical debt, added tests and environment scripts. Key generated files:

- `report.json` — JSON report listing identified technical debt and proposed fixes.
- `requirements.txt` — Python dependencies
- `Dockerfile` — Docker image that can run tests
- `setup.sh` — Environment setup script for Linux/macOS
- `run_test.sh` — Test runner for Linux/macOS
- `run_test.bat` — Test runner for Windows
- `auto_test.py` — Automatic test executor that detects platform and runs the right test script, logging results to `logs/test_run.log`
- `tests/` — Unit tests (pytest)

## Setup
Linux/macOS

1. Ensure Python 3.8+ is installed.
2. Run `./setup.sh` to create a venv and install dependencies.
3. Activate the virtualenv: `source .venv/bin/activate`.

Windows

1. Ensure Python 3.8+ is installed.
2. Create and activate a venv (PowerShell):
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
3. Install dependencies: `pip install -r requirements.txt`

Environment variables

- `SECRET_KEY` (required): secret key for Flask. Must be set in the environment.
- `DATABASE_URL` (optional): database URL, defaults to `sqlite:///my_database.db`.

## Running tests

Linux/macOS:

- `./run_test.sh` (executable) runs pytest and prints `TEST PASSED` or `TEST FAILED`.

Windows:

- `run_test.bat` runs pytest and echoes `TEST PASSED` or `TEST FAILED`.

## Automatic test runner

Use `python auto_test.py` to run platform-appropriate tests. Logs are saved to `logs/test_run.log` and include timestamps and a final `TEST PASSED` or `TEST FAILED` line.

## Checking logs

Open `logs/test_run.log` to see a complete test output history. Each log entry is prefixed with an ISO 8601 UTC timestamp.

## Docker

Build the image:

```
docker build -t oswe-mini-prime .
```

Run (tests run by default):

```
docker run --rm -e SECRET_KEY=test-secret oswe-mini-prime
```

---

If you want any changes to the tests, fixes, or the report, tell me which piece to adjust next.