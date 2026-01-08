"""auto_test.py — detect environment, run platform test script, and log results.

Writes logs to logs/test_run.log including timestamp and final status line: TEST PASSED or TEST FAILED
"""
import os
import platform
import shlex
import subprocess
from datetime import datetime

LOG_PATH = os.path.join(os.path.dirname(__file__), "logs", "test_run.log")


def _ensure_logs_dir():
    d = os.path.dirname(LOG_PATH)
    os.makedirs(d, exist_ok=True)


def _run_command(cmd, shell=False):
    proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, shell=shell, text=True)
    return proc.returncode, proc.stdout


def main():
    _ensure_logs_dir()
    system = platform.system()
    # detect docker
    in_docker = os.path.exists("/.dockerenv") or os.environ.get("IN_DOCKER", "0") == "1"

    if system == "Windows":
        cmd = ["cmd.exe", "/c", "run_test.bat"]
        shell = False
    else:
        # for Linux/macOS (and Docker) use the shell script
        cmd = ["/bin/bash", "run_test.sh"]
        shell = False

    timestamp = datetime.utcnow().isoformat() + "Z"
    rc, output = _run_command(cmd, shell=shell)

    status = "TEST PASSED" if rc == 0 else "TEST FAILED"
    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] Return code: {rc}\n")
        f.write(output)
        f.write(f"{status}\n")
        f.write("\n")

    print(status)
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
