#!/bin/bash

# Setup script for Linux/macOS

set -e

echo "=== Setting up Python environment ==="

# Create virtual environment
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Create logs directory
mkdir -p logs

echo "=== Setup complete ==="
echo "To activate the environment, run: source venv/bin/activate"
