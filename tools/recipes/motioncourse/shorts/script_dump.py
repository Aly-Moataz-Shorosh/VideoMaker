"""Review B29 (Aly 2026-12-06): read each short's SCRIPT to make it self-contained. Prints the sentences around the short's current
pieces (MP3 seconds, '*' = in the short now), from `before` s before the first piece to `after` s after the last one, so the edit can
drop filler and extend the example to its result. Output: work/shorts/scripts/NN.txt
python -X utf8 script_dump.py <ids> [--before=40] [--after=200]"""
import json, sys
import make_mc as m
from mc_plan import PLAN
from pick_windows import sentences

arg = lambda k, d: float(next((a.split('=')[1] for a in sys.argv if a.startswith(f'--{k}=')), d))
B, A = arg('before', 40), arg('after', 200)
od = m.WORK / 'scripts'; od.mkdir(exist_ok=True)
cache = m.WORK / 'scripts' / 'pieces_v1.json'
C = json.load(open(cache, encoding='utf-8')) if cache.exists() else {}
for pid in [a for a in sys.argv[1:] if not a.startswith('--')]:
    row = next(r for r in PLAN if r[0] == pid); _, v, title, rng, typ, kw = row
    if pid not in C: C[pid] = m.pick(pid, v, rng, kw); json.dump(C, open(cache, 'w', encoding='utf-8'))
    pcs = C[pid]
    a0, b0 = pcs[0][0] - B, pcs[-1][1] + A
    out = [f'# {pid} ep{v} {title} | range {rng} | pieces {[(round(a, 1), round(b, 1)) for a, b in pcs]}']
    for s in sentences(a0, b0):
        inn = any(a - 0.4 <= s['a'] and s['b'] <= b + 0.4 for a, b in pcs)
        out.append(f"{s['a']:.1f}-{s['b']:.1f} {'*' if inn else ' '} {s['t']}")
    (od / f'{pid}.txt').write_text('\n'.join(out), encoding='utf-8')
    print(pid, len(out) - 1, 'sentences')
