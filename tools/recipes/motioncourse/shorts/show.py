"""print transcript sentences between MP3 seconds a and b: python -X utf8 show.py a b"""
import sys
from pick_windows import sentences
a, b = float(sys.argv[1]), float(sys.argv[2])
for s in sentences(a, b): print(f"{s['a']:.1f}-{s['b']:.1f}  {s['t']}")
