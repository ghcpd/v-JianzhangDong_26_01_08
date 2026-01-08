#!/bin/bash

# Run tests for Linux/macOS

echo "Running tests..."

python -m pytest tests/ -v

echo "Tests completed."