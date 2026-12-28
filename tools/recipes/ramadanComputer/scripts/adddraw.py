"""python adddraw.py snippet.py = put the functions in draw.py before the main part (a function that is already there is replaced)"""
import re, sys
import os; p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "draw.py")
t = open(p, encoding="utf8").read(); n = open(sys.argv[1], encoding="utf8").read().strip("\n") + "\n"
H = "# ---------- 2026-12-29: notes 73-126\n"; M = '\n\nif __name__ == "__main__":'
if H not in t: t = t.replace(M, "\n" + H + M, 1)
a, b = t.split(M, 1)
for blk in re.split(r"(?m)^(?=def )", n):
    if not blk.strip(): continue
    f = re.match(r"def (\w+)", blk)[1]; pat = re.compile(rf"(?ms)^def {f}\(.*?(?=^def |^# ----|\Z)")
    if pat.search(a): assert a.index(H) < pat.search(a).start(), f + " is an old function"; a = pat.sub(lambda m: blk.rstrip("\n") + "\n", a, 1)
    else: a = a.rstrip("\n") + "\n" + blk.rstrip("\n") + "\n"
x = a.rstrip("\n") + "\n" + M + b; compile(x, p, "exec"); open(p, "w", encoding="utf8", newline="\n").write(x); print("ok")
