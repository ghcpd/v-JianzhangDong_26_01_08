#!/usr/bin/env python3
"""Automatic test execution script for technical debt verification.

This script detects the current environment (Windows/Linux/Docker) and runs
the appropriate test script. Results are logged to logs/test_run.log with
timestamp and final status (TEST PASSED or TEST FAILED).
"""

import os
import sys
import platform
import subprocess
import datetime
from pathlib import Path


def get_environment() -> str:
    """Detect current environment.
    
    Returns:
        str: Environment type ('windows', 'linux', or 'docker').
    """
    if os.path.exists('/.dockerenv'):
        return 'docker'
    elif platform.system() == 'Windows':
        return 'windows'
    else:
        return 'linux'


def ensure_logs_directory() -> Path:
    """Create logs directory if it doesn't exist.
    
    Returns:
        Path: Path to logs directory.
    """
    logs_dir = Path('logs')
    logs_dir.mkdir(exist_ok=True)
    return logs_dir


def run_tests(environment: str) -> int:
    """Run appropriate test script based on environment.
    
    Args:
        environment: Environment type ('windows', 'linux', or 'docker').
    
    Returns:
        int: Exit code from test script (0 for success, non-zero for failure).
    """
    if environment == 'windows':
        script = 'run_test.bat'
        command = [script]
    else:
        script = 'run_test.sh'
        command = ['bash', script]
    
    if not os.path.exists(script):
        print(f'ERROR: {script} not found')
        return 1
    
    print(f'Running tests on {environment} using {script}...')
    result = subprocess.run(command, capture_output=True, text=True)
    return result.returncode, result.stdout, result.stderr


def log_test_results(logs_dir: Path, environment: str, returncode: int, 
                     stdout: str, stderr: str) -> None:
    """Log test results to file.
    
    Args:
        logs_dir: Path to logs directory.
        environment: Environment type.
        returncode: Exit code from test script.
        stdout: Standard output from test script.
        stderr: Standard error from test script.
    """
    log_file = logs_dir / 'test_run.log'
    
    timestamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    status = 'TEST PASSED' if returncode == 0 else 'TEST FAILED'
    
    with open(log_file, 'w') as f:
        f.write(f'Timestamp: {timestamp}\n')
        f.write(f'Environment: {environment}\n')
        f.write(f'Exit Code: {returncode}\n')
        f.write('=' * 80 + '\n')
        f.write('STDOUT:\n')
        f.write('=' * 80 + '\n')
        f.write(stdout)
        f.write('\n' + '=' * 80 + '\n')
        f.write('STDERR:\n')
        f.write('=' * 80 + '\n')
        f.write(stderr)
        f.write('\n' + '=' * 80 + '\n')
        f.write(f'Final Status: {status}\n')
    
    print(f'\nTest results logged to {log_file}')
    print(f'Final Status: {status}')


def main() -> int:
    """Main execution function.
    
    Returns:
        int: Exit code (0 for success, 1 for failure).
    """
    try:
        # Detect environment
        environment = get_environment()
        print(f'Detected environment: {environment}')
        
        # Ensure logs directory exists
        logs_dir = ensure_logs_directory()
        
        # Run tests
        returncode, stdout, stderr = run_tests(environment)
        
        # Log results
        log_test_results(logs_dir, environment, returncode, stdout, stderr)
        
        # Return exit code
        return returncode
        
    except Exception as e:
        print(f'ERROR: {str(e)}', file=sys.stderr)
        logs_dir = ensure_logs_directory()
        log_file = logs_dir / 'test_run.log'
        
        timestamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        with open(log_file, 'w') as f:
            f.write(f'Timestamp: {timestamp}\n')
            f.write(f'Error: {str(e)}\n')
            f.write('Final Status: TEST FAILED\n')
        
        return 1


if __name__ == '__main__':
    sys.exit(main())
