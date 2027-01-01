"""only what he says, one line per row, for a quick read of many episodes: python record/say2.py 9 10 11"""
import sys, importlib, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.stdout.reconfigure(encoding="utf8")
for n in map(int, sys.argv[1:]):
    e = importlib.import_module(f"ep{n:02d}"); print(f"\n##### {n} {e.T_}")
    for s, r in e.S: print("==", s); [print("-", x[0]) for x in r]
