"""Overflow check of every built file, 4 groups at a time (~20 s). Run from the knowledge folder: python record/check_all.py"""
import glob, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
sys.stdout.reconfigure(encoding="utf8")
FILES = sorted(glob.glob("record/ep*_script.html")) + glob.glob("record/map30.html") + glob.glob("record/record.html")


def check(group):
    r = subprocess.run([sys.executable, "record/check_overflow.py", *map(os.path.abspath, group)], capture_output=True, encoding="utf8")
    got = [x.split("\n", 1) for x in r.stdout.split("@")[1:]]
    assert len(got) == len(group), r.stderr[-400:]
    return [(os.path.basename(a), b.strip()) for a, b in got]


with ThreadPoolExecutor(4) as x: R = sum(x.map(check, [FILES[i::4] for i in range(4)]), [])
bad = [(a, b) for a, b in R if not b.startswith("0 problems")]
for a, b in bad: print(a, b)
print(len(R), "files, clean:", len(R) - len(bad))
