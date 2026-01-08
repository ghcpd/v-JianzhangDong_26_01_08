import os
import platform
import subprocess
from datetime import datetime

LOG_DIR = "logs"
LOG_FILE = os.path.join(LOG_DIR, "test_run.log")

os.makedirs(LOG_DIR, exist_ok=True)


def _now():
    return datetime.utcnow().isoformat() + "Z"


def run_script(cmd, shell=False):
    with open(LOG_FILE, "a", encoding="utf-8") as fh:
        fh.write(f"[{_now()}] Running: {cmd}\n")
        try:
            proc = subprocess.run(cmd, shell=shell, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            fh.write(proc.stdout)
            return proc.returncode
        except Exception as e:
            fh.write(str(e) + "\n")
            return 1


def main():
    system = platform.system()
    is_docker = os.path.exists("/.dockerenv") or os.environ.get("IN_DOCKER") == "1"

    if is_docker or system in ("Linux", "Darwin"):
        cmd = ["bash", "run_test.sh"]
    elif system == "Windows":
        cmd = ["cmd", "/c", "run_test.bat"]
    else:
        # fallback
        cmd = ["bash", "run_test.sh"]

    rc = run_script(cmd)
    status_line = "TEST PASSED" if rc == 0 else "TEST FAILED"
    with open(LOG_FILE, "a", encoding="utf-8") as fh:
        fh.write(f"[{_now()}] {status_line}\n")

    if rc != 0:
        raise SystemExit(rc)


if __name__ == "__main__":
    main()
