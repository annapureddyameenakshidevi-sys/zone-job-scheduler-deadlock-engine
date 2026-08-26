import subprocess
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
scripts = [
    "fcfs.py", "sjf.py", "srtf.py", "round_robin.py",
    "priority.py", "peterson.py", "bankers.py", "memory_translation.py"
]
for script in scripts:
    print("\n" + "="*72)
    print(script)
    print("="*72)
    subprocess.run([sys.executable, str(BASE / script)], check=True)
