"""Read the scripts as plain text: the words he says, the picture beside them, AND the words inside the drawings.
python record/read_eps.py 7 8            print episodes (2 at a time: the output is long)
python record/read_eps.py find بيت صفر   every line of all 30 that has one of the words (use it before AND after changing an example)
python record/read_eps.py check          reel lines match exactly one script line, reel episode numbers, every named simulator file exists"""
import glob, importlib, os, re, sys
sys.stdout.reconfigure(encoding="utf8")
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from build import EPS
TAG = re.compile(r"<[^>]+>")
ep = lambda n: importlib.import_module(f"ep{n:02d}")
inside = lambda x: " | ".join(w.strip() for d in x[2:] for w in TAG.sub("\n", str(d)).split("\n") if w.strip())


def lines(n):
    e = ep(n)
    yield "محتاج", e.NEED
    for k, v in zip(("قبل", "نكسب", "الجاية"), e.CTX): yield k, v
    for t in e.TRY: yield "جرّب", " | ".join([t[0], t[1], " / ".join(x[1] for x in t[2]), t[3]])
    for s, r in e.S:
        for x in r:
            d = inside(x); yield s, f"{x[0]}  ⟦{x[1]}⟧" + (f"  ⟪رسمة: {d}⟫" if d else "")
    yield "ريل", e.REEL_TEXT + " | " + " / ".join(f"{x[0]} ⟦{x[1]}⟧" for x in e.REEL)


a = sys.argv[1:]
if a and a[0] == "find":
    for n in EPS:
        for s, t in lines(n):
            if any(w in t for w in a[1:]): print(n, s, "-", t)
elif a and a[0] == "check":
    have = {os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(HERE, "..", "simulator", "**", "*"), recursive=True)}; bad = 0
    for n in EPS:
        e = ep(n); says = [x[0] for _, r in e.S for x in r]
        for k, p, *_ in e.REEL:
            if not hasattr(e, "REEL_OWN") and sum(k in s for s in says) != 1: bad += 1; print(n, "reel line not matched once:", k)
            for m in re.findall(r"الحلقة (\d+) كاملة", p):
                if int(m) != n: bad += 1; print(n, "reel says episode", m)
        for f in set(re.findall(r"((?:تشغيل|الحلقة)_[^\s«»\"'،.:)]+)", " ".join(t for _, t in lines(n)))):
            if f not in have: bad += 1; print(n, "missing file:", f)
    print("problems:", bad)
else:
    for n in map(int, a):
        print(f"\n##### {n} {ep(n).T_}"); last = ""
        for s, t in lines(n):
            if s != last: print("==", s); last = s
            print("-", t)
