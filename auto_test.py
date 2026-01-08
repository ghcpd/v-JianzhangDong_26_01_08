import platform
import subprocess
import datetime
import os

def main():
    os_name = platform.system()
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    log_file = "logs/test_run.log"
    
    with open(log_file, "a") as log:
        log.write(f"[{timestamp}] Starting tests on {os_name}\n")
        
        if os_name == "Windows":
            script = "run_test.bat"
        else:
            script = "./run_test.sh"
        
        try:
            result = subprocess.run([script], capture_output=True, text=True, shell=True)
            log.write(result.stdout)
            log.write(result.stderr)
            if result.returncode == 0:
                log.write(f"[{timestamp}] TEST PASSED\n")
            else:
                log.write(f"[{timestamp}] TEST FAILED\n")
        except Exception as e:
            log.write(f"[{timestamp}] Error running tests: {str(e)}\n")
            log.write(f"[{timestamp}] TEST FAILED\n")

if __name__ == "__main__":
    main()