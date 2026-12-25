"""Overflow check of every built file, 3 at a time (~40 s). Run from the knowledge folder: python record/check_all.py"""
import glob, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
sys.stdout.reconfigure(encoding="utf8")
FILES = sorted(glob.glob("record/ep*_script.html")) + glob.glob("record/map30.html") + glob.glob("record/record.html")


def check(p):
    r = subprocess.run([sys.executable, "record/check_overflow.py", os.path.abspath(p)], capture_output=True, encoding="utf8")
    return os.path.basename(p), (r.stdout + r.stderr[-200:]).strip()


with ThreadPoolExecutor(3) as x: R = list(x.map(check, FILES))
bad = [(a, b) for a, b in R if not b.startswith("0 problems")]
for a, b in bad: print(a, b)
print(len(R), "files, clean:", len(R) - len(bad))
