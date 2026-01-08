#!/usr/bin/env python3
import os
import platform
import subprocess
import datetime
from pathlib import Path

LOG_FILE = Path('logs/test_run.log')
LOG_FILE.parent.mkdir(exist_ok=True)

def write_log(msg):
    ts = datetime.datetime.utcnow().isoformat() + 'Z'
    with LOG_FILE.open('a', encoding='utf-8') as f:
        f.write(f"[{ts}] {msg}\n")


def main():
    system = platform.system()
    # detect docker
    in_docker = os.path.exists('/.dockerenv')
    if in_docker or os.getenv('IN_DOCKER') == '1':
        cmd = ['./run_test.sh']
    elif system == 'Windows':
        cmd = ['cmd', '/c', 'run_test.bat']
    else:
        cmd = ['./run_test.sh']

    write_log(f"Starting tests on {system}; command: {' '.join(cmd)}")
    try:
        proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False, text=True)
        write_log(proc.stdout)
        if proc.returncode == 0:
            write_log('TEST PASSED')
            print('TEST PASSED')
            return 0
        else:
            write_log('TEST FAILED')
            print('TEST FAILED')
            return proc.returncode
    except Exception as e:
        write_log(f'ERROR running tests: {e}')
        write_log('TEST FAILED')
        print('TEST FAILED')
        return 2

if __name__ == '__main__':
    raise SystemExit(main())