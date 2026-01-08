#!/usr/bin/env bash
set -euo pipefail

python -m venv .venv
. .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

# initialize sqlite DB for local development
python -c "from database import init_db; init_db()"

echo "Setup complete. Activate the virtualenv with: source .venv/bin/activate" 
