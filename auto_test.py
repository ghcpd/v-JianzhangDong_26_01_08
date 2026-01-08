import os
import platform
import subprocess
from datetime import datetime

LOG_DIR = os.path.join(os.path.dirname(__file__), 'logs')
LOG_FILE = os.path.join(LOG_DIR, 'test_run.log')


def _running_in_docker():
    # Fast heuristic: /.dockerenv exists or cgroup mentions docker
    try:
        if os.path.exists('/.dockerenv'):
            return True
        with open('/proc/1/cgroup', 'rt') as fh:
            return 'docker' in fh.read() or 'kubepods' in fh.read()
    except Exception:
        return False


def main():
    os.makedirs(LOG_DIR, exist_ok=True)

    system = platform.system()
    if system == 'Windows':
        cmd = ['cmd', '/c', 'run_test.bat']
    else:
        # treat non-Windows machines (including containers) as POSIX
        cmd = ['bash', 'run_test.sh']

    if _running_in_docker():
        # In container environments prefer the POSIX script
        cmd = ['bash', 'run_test.sh']

    now = datetime.utcnow().isoformat() + 'Z'

    proc = subprocess.run(cmd, capture_output=True, text=True)

    with open(LOG_FILE, 'a', encoding='utf-8') as fh:
        fh.write(f"=== Test run at {now} ===\n")
        fh.write(proc.stdout or '')
        if proc.stderr:
            fh.write('\n--- STDERR ---\n')
            fh.write(proc.stderr)
        fh.write('\n')
        status = 'TEST PASSED' if proc.returncode == 0 else 'TEST FAILED'
        fh.write(status + '\n\n')

    print(status)
    return proc.returncode


if __name__ == '__main__':
    raise SystemExit(main())