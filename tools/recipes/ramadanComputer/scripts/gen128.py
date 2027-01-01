"""Note 128-159: builds a new epNN.py from the archived scripts (archive/before_note_128/record) + new lines.
K(ep, "start of a line") = that old line word for word. K(ep, "start", say=..., pic=..., draw=...) = the old line with one part replaced. Everything else = a new line."""
import importlib.util, os, re, sys
R = os.path.dirname(os.path.abspath(__file__)); OLD = os.path.join(R, "../archive/before_note_128/record"); sys.path.insert(0, R); sys.stdout.reconfigure(encoding="utf8")
RAW = {n: open(f"{OLD}/ep{n:02d}.py", encoding="utf8").read().split("\n") for n in range(1, 31)}
def mod(n):
    s = importlib.util.spec_from_file_location(f"old{n}", f"{OLD}/ep{n:02d}.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def K(n, key, say=None, pic=None, draw=None, sub=()):
    h = [l for l in RAW[n] if re.match(r' ?\(f?"', l) and l.lstrip(' (f"').startswith(key)]
    assert len(h) == 1, (n, key, len(h)); l = re.sub(r"\]?\)?,?$", "", h[0].strip()) if h[0].rstrip().endswith("]),") else h[0].strip().rstrip(",")
    if not l.endswith(")"): l += ")"
    m = re.match(r'^\((f?"(?:[^"\\]|\\.)*"), (f?"(?:[^"\\]|\\.)*")(?:, (.*))?\)$', l); assert m, l[:120]
    a, b, d = m.groups(); q = lambda t: '"' + t.replace('"', "'") + '"'
    a = q(say) if say else a; b = q(pic) if pic else b; d = draw if draw else d
    for x, y in sub:
        assert x in a or x in b, (key, x); a = a.replace(x, y); b = b.replace(x, y)
    return f"({a}, {b}" + (f", {d}" if d and d != "-" else "") + ")"
def N(say, pic, draw=""): assert '"' not in say + pic, say[:60]; return f'("{say}", "{pic}"' + (f", {draw}" if draw else "") + ")"
LAB = {}
for n in range(1, 31):
    for i, t in re.findall(r'\("(E\d+)", "([^"]*)"\)', "\n".join(RAW[n])): LAB.setdefault(i, t)
for f in sorted(os.listdir(R)):      # labels written in the new files
    if re.match(r"ep\d\d\.py$", f):
        for i, t in re.findall(r'\("(E\d+)", "([^"]*)"\)', open(f"{R}/{f}", encoding="utf8").read()): LAB.setdefault(i, t)
def write(n, title, need, ctx, tries, secs, reel_text, reel, labels={}, promo=None, extra=""):
    LAB.update(labels); o = ['from draw import *', f'N, T_ = {n}, "{title}"', f'NEED = "{need}"'] + ([f"PROMO = {promo!r}"] if promo else []) + [f"CTX = {ctx!r}", "TRY = [", *(f" {t!r}," for t in tries), "]", "S = ["]
    for t, L in secs: o += [f'("{t}", ['] + [" " + l + ("," if i < len(L) - 1 else "]),") for i, l in enumerate(L)]
    ids = []; [ids.append(i) for t, L in secs for l in L for i in re.findall(r"\[(E\d+)\]", l) if i not in ids]; miss = [i for i in ids if i not in LAB]; assert not miss, miss
    o += ["]", f'REEL_TEXT = "{reel_text}"', f"REEL = {reel!r}", "SRC = [" + ", ".join(f'("{i}", "{LAB[i]}")' for i in ids) + "]"] + ([extra] if extra else [])
    open(f"{R}/ep{n:02d}.py", "w", encoding="utf8", newline="\n").write("\n".join(o) + "\n")
    import subprocess; r = subprocess.run([sys.executable, "-c", f"import sys;sys.path.insert(0,r'{R}');import ep{n:02d} as e;w=sum(len(x[0].split()) for _,r in e.S for x in r);print('ep{n}',len(e.S),'sections',sum(len(r) for _,r in e.S),'lines',w,'words');[print('REEL?',k) for k,*_ in e.REEL if sum(k in x[0] for _,r in e.S for x in r)!=1]"], capture_output=True, text=True, encoding="utf8", env={**os.environ, "PYTHONIOENCODING": "utf8"}); print(r.stdout, r.stderr[-900:])
def T(n, title, **k):
    """an old experiment card, by its title; k: steps, vids, warn, name"""
    t = next(x for x in mod(n).TRY if x[0] == title); return (k.get("name", t[0]), k.get("steps", t[1]), k.get("vids", t[2]), k.get("warn", t[3]))
