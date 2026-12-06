import os
from pathlib import Path
import subprocess
import time

logs = Path("CAPSTONE_BASELINE_LOGS").resolve()
work = Path((logs / "working-directory.txt").read_text().strip())
root = work / "Project 2"
home = work / "streamlit-home"
home.mkdir(exist_ok=True)
command = [
    ".venv-offline/bin/python", "-B", "-m", "streamlit", "run", "app.py",
    "--server.address", "127.0.0.1", "--server.port", "8765",
    "--server.headless", "true", "--server.fileWatcherType", "poll",
    "--browser.gatherUsageStats", "false",
]
env = {**os.environ, "HOME": str(home), "PYTHONPATH": "src"}
with (logs / "project2-streamlit-retry.log").open("w") as stream, (logs / "project2-streamlit-health-retry.log").open("w") as health:
    print("+", *command, file=stream, flush=True)
    process = subprocess.Popen(command, cwd=root, env=env, stdout=stream, stderr=subprocess.STDOUT)
    try:
        for _ in range(12):
            if process.poll() is not None:
                break
            result = subprocess.run(
                ["curl", "--noproxy", "*", "--max-time", "2", "--fail", "--silent",
                 "--show-error", "-i", "http://127.0.0.1:8765/_stcore/health"],
                stdout=health, stderr=subprocess.STDOUT,
            )
            if result.returncode == 0:
                print("Health check HTTP success.", file=health)
                break
            time.sleep(1)
        print(f"Server return code before cleanup: {process.poll()}", file=health)
    finally:
        if process.poll() is None:
            process.terminate()
        process.wait(timeout=10)
