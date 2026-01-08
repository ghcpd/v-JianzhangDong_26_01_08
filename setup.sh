#!/usr/bin/env bash
set -e

python3 -m venv .venv
. .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

echo "Virtual environment created in .venv and dependencies installed."