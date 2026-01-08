#!/usr/bin/env bash
set -e
mkdir -p logs
# ensure SECRET_KEY is set for config import
if [ -z "${SECRET_KEY:-}" ]; then
  export SECRET_KEY=test-secret
fi
pytest -q
EXIT_CODE=$?
if [ $EXIT_CODE -eq 0 ]; then
  echo "TEST PASSED"
  exit 0
else
  echo "TEST FAILED"
  exit $EXIT_CODE
fi