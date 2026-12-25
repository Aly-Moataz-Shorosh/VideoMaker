"""Is anything on a drawing BEFORE its line is said? (Aly 2026-12-24: «و مفيش قفذات»: a name, a unit or an answer on the screen before he says it is a jump too.)
python record/draw_first.py [NN ...]   names = English words and units first SEEN before they are first SAID (all episodes count) · numbers = first seen before said in this episode
Not every line is a mistake (a table of numbers he reads one by one is fine): look at each and decide."""
import importlib, os, re, sys
sys.stdout.reconfigure(encoding="utf8")
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from build import EPS
TAG = re.compile(r"<[^>]+>"); SKIP = set("a b c d w x y m e n p h k g i t".split())
WORDS = {"صفر": "0", "واحد": "1", "واحدة": "1", "اتنين": "2", "تلاتة": "3", "تلات": "3", "أربعة": "4", "أربع": "4", "خمسة": "5", "خمس": "5", "ستة": "6", "سبعة": "7", "تمانية": "8", "تمن": "8", "تسعة": "9", "عشرة": "10"}
text = lambda x: "\n".join(w.strip() for d in x[2:] for w in TAG.sub("\n", str(d)).split("\n") if w.strip())
lat = lambda s: [w for w in re.findall(r"[A-Za-zΩ][A-Za-zΩ'\-]*", s)]
num = lambda s: [w.replace(",", "") for w in re.findall(r"\d[\d,]*(?:\.\d+)?", s)]
key = lambda w: w.lower().rstrip("s")
only = set(map(int, sys.argv[1:])); said = set()
for n in EPS:
    e = importlib.import_module(f"ep{n:02d}"); nums = set(); out = []
    for s, rows in e.S:
        for x in rows:
            said |= {key(w) for w in lat(x[0])}; nums |= set(num(x[0])) | {v for k, v in WORDS.items() if k in x[0]}
            for w in list(nums):
                if set(w) <= set("01") and len(w) > 2: nums |= {"0", "1"}
            t = text(x)
            a = sorted({w for w in lat(t) if key(w) not in said and w.lower() not in SKIP}); b = sorted({w for w in num(t) if w not in nums}, key=float)
            if a: out.append(f"  names {a}  <- {x[0][:80]}")
            if b: out.append(f"  numbers {b}  <- {x[0][:80]}")
            nums |= set(b); said |= {key(w) for w in a}
    if (not only or n in only) and out: print(f"## {n}"); print("\n".join(out))
