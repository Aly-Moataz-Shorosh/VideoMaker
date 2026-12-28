"""Small safe editor for the script files epNN.py (29 Dec 2026, 54 notes in one evening). Every key must match exactly ONE line, or it stops and writes nothing.
from ed import Ep; e = Ep(5); e.set("start of a line", '''("new line", "on screen", drawing())'''); e.after(key, lines); e.before(key, lines); e.drop(key); e.rep(old, new); e.section("before this section", "new title", lines); e.src(("E365", "label")); e.save()
save() = compiles the file, prints the word count, reel lines that got lost, sources on screen that are not in SRC, and E-numbers with no evidence. Then: build.py 5, look at the page, edits.py done"""
import os, re, importlib.util, sys
R = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, R); sys.stdout.reconfigure(encoding="utf8")
class Ep:
    def __init__(s, n): s.n = n; s.p = f"{R}/ep{n:02d}.py"; s.t = open(s.p, encoding="utf8").read().split("\n")
    def i(s, k, all=False):
        h = [i for i, l in enumerate(s.t) if k in l and (all or l.startswith(' ("') or l.startswith(' (f"') or l.startswith('("'))]
        if len(h) != 1: raise SystemExit(f"ep{s.n}: {len(h)} lines for: {k}  {h}")
        return h[0]
    def set(s, k, new): i = s.i(k); s.t[i:i + 1] = s.fix(i, new); return s
    def fix(s, i, new):
        """keep the closing of the section ( ]), ) when the replaced line was its last one"""
        end = re.search(r"\]\),?$", s.t[i]); L = new.strip("\n").split("\n")
        L = [(" " + l if l.startswith('(') else l) for l in L]
        L = [l if l.rstrip().endswith(",") else l + "," for l in L]
        if end: L[-1] = L[-1].rstrip().rstrip(",") + end[0]
        return L
    def after(s, k, new):
        i = s.i(k); end = re.search(r"\]\),?$", s.t[i])
        L = [(" " + l if l.startswith('(') else l) for l in new.strip("\n").split("\n")]; L = [l if l.rstrip().endswith(",") else l + "," for l in L]
        if end: s.t[i] = s.t[i][:end.start()] + ","; L[-1] = L[-1].rstrip().rstrip(",") + end[0]
        s.t[i + 1:i + 1] = L; return s
    def before(s, k, new):
        i = s.i(k); L = [(" " + l if l.startswith('(') else l) for l in new.strip("\n").split("\n")]; s.t[i:i] = [l if l.rstrip().endswith(",") else l + "," for l in L]; return s
    def drop(s, k):
        i = s.i(k); end = re.search(r"\]\),?$", s.t[i]); del s.t[i]
        if end: s.t[i - 1] = s.t[i - 1].rstrip().rstrip(",") + end[0]
        return s
    def rep(s, a, b, n=1):
        x = "\n".join(s.t); c = x.count(a)
        if c != n: raise SystemExit(f"ep{s.n}: {c} times: {a}")
        s.t = x.replace(a, b).split("\n"); return s
    def section(s, before, title, body):
        """a new section before the section whose title is `before`"""
        i = s.i(f'("{before}", ['); L = [(" " + l if l.startswith('(') else l) for l in body.strip("\n").split("\n")]
        L = [l if l.rstrip().endswith(",") else l + "," for l in L]; L[-1] = L[-1].rstrip().rstrip(",") + "]),"
        s.t[i:i] = [f'("{title}", ['] + L; return s
    def src(s, *it):
        i = next(i for i, l in enumerate(s.t) if l.startswith("SRC = [")); x = s.t[i]; j = i
        while not s.t[j].rstrip().endswith("]"): j += 1
        s.t[j] = s.t[j].rstrip()[:-1] + "".join(f', ("{a}", "{b}")' for a, b in it) + "]"; return s
    def save(s):
        x = "\n".join(s.t); compile(x, s.p, "exec"); open(s.p, "w", encoding="utf8", newline="\n").write(x)
        for m in ("draw", f"ep{s.n:02d}"): sys.modules.pop(m, None)
        sp = importlib.util.spec_from_file_location("x", s.p); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
        A = [x[0] for _, r in m.S for x in r]; E = {k for k, _ in m.SRC}; import json
        bad = [k for k, _ in m.REEL if sum(k in a for a in A) != 1] if not hasattr(m, "REEL_OWN") else []
        used = set(re.findall(r"\[(E\d+)\]", str(m.S))); ev = {r["id"] for r in json.load(open(R + "/../research/evidence.json", encoding="utf8"))}
        print(f"ep{s.n} saved, words {sum(len(a.split()) for a in A)}", "REEL lost: " + str(bad) if bad else "", "not in SRC: " + str(sorted(used - E)) if used - E else "", "no evidence: " + str(sorted((used | E) - ev)) if (used | E) - ev else "", "in SRC, not on screen: " + str(sorted(E - used)) if E - used else "")
