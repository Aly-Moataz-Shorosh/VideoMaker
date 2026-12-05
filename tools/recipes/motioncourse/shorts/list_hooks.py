"""print candidate hook phrases (2-7 s between pauses) of a short with their MP3 seconds, to pick a hook by hand -> HOOKW in mc_plan.py"""
import json, sys
import make_mc as m
from mc_plan import PLAN
for pid in [a for a in sys.argv[1:] if not a.startswith('--')]:
    row = next(r for r in PLAN if r[0] == pid); _, v, title, rng, typ, kw = row
    pieces = json.load(open(m.WORK / 'closing_pieces.json')) if v == 26 else m.pick(pid, v, rng, kw)
    p = json.load(open(m.WORK / f'props_{pid}.json', encoding='utf-8'))
    body = p['voice'][1:] if p['hookD'] > 0 else p['voice']
    words = json.load(open(m.WORK / f'words_{pid}.json', encoding='utf-8'))
    def mp3(x):
        for k, vv in enumerate(body):
            if vv['at'] <= x <= vv['at'] + vv['d']: return pieces[k][0] + x - vv['at']
    W = [dict(w=w['w'], a=mp3(w['start']), b=mp3(w['end'])) for w in words if w['start'] >= (p['hookD'] or 0)]
    W = [w for w in W if w['a'] is not None and w['b'] is not None]
    tot = len(W); print('=====', pid, title)
    i = 0
    while i < len(W):
        j = i
        while j + 1 < len(W) and W[j + 1]['a'] - W[j]['b'] < 0.35 and W[j + 1]['b'] - W[i]['a'] < 7.5: j += 1
        d = W[j]['b'] - W[i]['a']
        if d >= 1.8 and i > tot * (0 if '--all' in sys.argv else 0.3): print(f"  {W[i]['a']:.2f}-{W[j]['b']:.2f} ({d:.1f}s) " + ' '.join(w['w'] for w in W[i:j + 1]))
        i = j + 1
