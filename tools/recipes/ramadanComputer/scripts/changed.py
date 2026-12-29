"""python changed.py <backup folder> 2 3 4 … = every line that is new or changed against the backup, with its section and its page in the finished PDF (json on stdout when --json)"""
import difflib, importlib.util, json, os, re, sys, warnings
warnings.filterwarnings("ignore"); sys.stdout.reconfigure(encoding="utf8")
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
def load(p):
    s = importlib.util.spec_from_file_location("m" + str(abs(hash(p))), p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
N = lambda t: re.sub("[\u064b-\u0652\u0640]", "", t)
W = lambda t: {w for w in re.findall(r"[\u0621-\u064a]{4,}|[A-Za-z]{4,}|\d{2,}", N(t))}
def pages(ep):
    import fitz
    return [W(g.get_text()) for g in fitz.open(f"{H}/../06_السكريبتات/الحلقة_{ep:02d}.pdf")]
def rows(ep, old_dir):
    a, b = load(f"{old_dir}/ep{ep:02d}.py"), load(f"{H}/ep{ep:02d}.py"); O = [r[0] for s in a.S for r in s[1]]; P = pages(ep); o = []
    for t, R in b.S:
        for r in R:
            if r[0] in O: continue
            near = difflib.get_close_matches(r[0], O, 1, .6); w = W(r[0]); q = [len(w & p) for p in P]; g = q.index(max(q)) + 1
            o.append(dict(ep=ep, sec=t, say=r[0], pic=r[1], old=near[0] if near else "", page=g, hit=round(max(q) / max(len(w), 1), 2)))
    return o
if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if x != "--json"]; R = [r for n in a[1:] for r in rows(int(n), a[0])]
    if "--json" in sys.argv: print(json.dumps(R, ensure_ascii=False))
    else:
        for r in R: print(f"ep{r['ep']} p{r['page']} ({r['hit']}) {'~' if r['old'] else '+'} {r['sec']}: {r['say'][:90]}")
