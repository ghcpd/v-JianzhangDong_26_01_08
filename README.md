# Project — environment and tests

This repository contains a small Flask app and the supporting scripts to reproduce the
development environment, run tests, and verify that identified technical-debt items
have been fixed.

## What I changed / added ✅
- Fixed security and correctness issues in `config.py`, `models.py`, `database.py`, `app.py`, `services/*`, and `utils/*`.
- Added unit + integration tests under `tests/` (pytest).
- Added environment replication and test automation files:
  - `requirements.txt`, `Dockerfile`, `setup.sh`
  - `run_test.sh` (Linux/macOS), `run_test.bat` (Windows)
  - `auto_test.py` — detects OS/Docker, runs tests, writes `logs/test_run.log`
- Created `report.json` listing discovered technical-debt issues and fixes.

## Quickstart — Linux / macOS
1. python3 -m venv .venv; source .venv/bin/activate
2. pip install -r requirements.txt
3. ./setup.sh
4. ./run_test.sh

## Quickstart — Windows (PowerShell)
1. python -m venv .venv
2. .\.venv\Scripts\Activate.ps1
3. pip install -r requirements.txt
4. python -m pytest -q

## Running in Docker
- Build: docker build -t myapp:local .
- Run: docker run -e SECRET_KEY=change-me -p 5000:5000 myapp:local

## Using the automation
- Run all tests and write logs: python auto_test.py
- Check `logs/test_run.log` for timestamped output and final `TEST PASSED` / `TEST FAILED` line.

## Files of interest
- `app.py` — Flask application factory
- `database.py` — DB engine, session helper, `init_db()`
- `models.py` — SQLAlchemy models (uses Numeric for money)
- `services/` — thin service layer with pagination and validation
- `utils/` — helper functions with correct numeric handling
- `tests/` — pytest test-suite
- `report.json` — technical-debt report and the applied fixes

If you'd like, I can open a PR with these changes or split them into smaller commits.」}