# Project Overview

This repository includes a small Flask application with improved best practices, tests, and environment scripts.

## Generated/Updated files

- `config.py` — uses environment variables for secrets and config instead of hard-coded secrets.
- `database.py` — uses a context manager for DB sessions, sqlite connect args, and an opt-in table creation.
- `models.py` — modern SQLAlchemy API, uses `Numeric` for monetary values and adds constraints.
- `services/` — updated to use context-managed DB sessions and better serialization.
- `utils/` — improved `format_currency` and `is_email_valid`.
- `tests/` — `conftest.py` and unit tests for services using an in-memory DB.
- `requirements.txt` — dependencies.
- `Dockerfile` — basic container image.
- `setup.sh` — sets up a Python venv and installs deps (Linux/macOS).
- `run_test.sh` / `run_test.bat` — run tests and ensure logs directory exists.
- `auto_test.py` — detects environment (Linux/macOS/Windows/Docker), runs the appropriate test script, and writes logs to `logs/test_run.log` with timestamps and a final `TEST PASSED` or `TEST FAILED` line.

## Setup

Linux/macOS:

1. `bash setup.sh`
2. `source .venv/bin/activate`

Windows (PowerShell):

1. `python -m venv .venv`
2. `.\.venv\Scripts\Activate.ps1`
3. `pip install -r requirements.txt`

## Running tests

Linux/macOS:

- `bash run_test.sh`

Windows:

- `run_test.bat`

## Automatic test runner

- `python auto_test.py` will detect the environment and run the correct test script, writing results to `logs/test_run.log`. The log file contains a timestamped run and ends with `TEST PASSED` or `TEST FAILED`.

## Notes

- Secrets and production configuration should be provided via environment variables.
- For production, set `FLASK_DEBUG=0` and appropriate `SECRET_KEY` and `DATABASE_URL`.
