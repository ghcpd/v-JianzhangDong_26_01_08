# Project — Environment & Tests

This repository received a small cleanup: session handling, model improvements, basic validation, test suite, and environment/run scripts were added so you can reproduce and verify the fixes.

Files added or changed
- `config.py` — loads configuration from environment variables instead of hard-coded secrets.
- `database.py` — safer session management, `init_db()` helper to create schema and seed data.
- `models.py` — modern SQLAlchemy imports, column constraints and foreign key.
- `app.py` — `create_app()` factory, `/health`, configurable host/port and debug.
- `services/` — services now use context-managed sessions.
- `utils/` — improved `format_currency` and `is_email_valid`.
- `tests/` — unit tests (`pytest`) for utilities and endpoints.
- `requirements.txt` — minimal dependency list.
- `run_test.sh`, `run_test.bat` — platform test runners.
- `setup.sh` — convenience script to create a virtualenv and install deps (Linux/macOS).
- `auto_test.py` — automatic test runner that detects the environment and logs results to `logs/test_run.log`.
- `Dockerfile` — image that installs requirements and runs the app.
- `report.json` — a structured list of the technical-debt issues found and how they were fixed.

Setup

Linux / macOS
1. Create a virtual environment and install dependencies:
   ./setup.sh

Windows (PowerShell)
1. Create and activate a venv:
   python -m venv .venv
   .\.venv\Scripts\Activate
2. Install dependencies:
   pip install -r requirements.txt

Running tests

- Linux / macOS:
  ./run_test.sh

- Windows (PowerShell / cmd):
  run_test.bat

Automatic testing

Run `auto_test.py` to let the script detect the platform (Windows, POSIX, or Docker), execute the appropriate test script, and append a timestamped result to `logs/test_run.log`.

Checking logs

- The file `logs/test_run.log` contains test run output and ends each run with either `TEST PASSED` or `TEST FAILED`.

Notes

- Secrets should be supplied via environment variables in production (see `config.py`).
- The test suite seeds a minimal dataset when needed. The tests are lightweight and intended to validate the repository-level fixes made here.