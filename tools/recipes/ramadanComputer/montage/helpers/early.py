"""S122 S127: which label stands on the screen before he says its word?  python early.py [seconds, default 1.2]      reads the times in the scene code and his words; a label whose own word comes later than that is printed."""
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)))); from ep import EP
import sys, os, re, json, glob
H = os.path.dirname(os.path.abspath(__file__)); V = os.path.abspath(H + '/../../../../..'); sys.path.insert(0, H + '/..'); sys.stdout.reconfigure(encoding='utf-8'); from plan import C; lim = float(sys.argv[1]) if len(sys.argv) > 1 else 1.2
W = json.load(open(next(q for q in (V + '/projects/2026-12-07 youtube ramadanComputer/input/' + EP + '/montage_work/src/ep_words.json', V + '/projects/2026-12-07 youtube ramadanComputer/knowledge/transcripts/ep%02d/data/ep_words.json' % int(EP[2:])) if os.path.exists(q)), encoding='utf8')); A = [w for g in W for w in g.get('w', g.get('words', []))]
def tw(w):
    if isinstance(w, dict): return float(w.get('s', w.get('start'))), w.get('w') or w.get('t') or w.get('word')
    z = [q for q in w if isinstance(q, str)][0]; return float([q for q in w if not isinstance(q, str)][0]), z
A = [tw(w) for w in A]; n = lambda s: re.sub(r'[^\u0621-\u064A0-9]', '', re.sub(r'[\u064B-\u0652]', '', s)).replace('أ', 'ا').replace('إ', 'ا').replace('آ', 'ا').replace('ة', 'ه').replace('ى', 'ي'); st = lambda s: re.sub(r'^(وال|بال|فال|لل|ال|و|ب|ف)(?=.{3})', '', n(s))
idx = open(V + '/motion-library/src/ram/index.tsx', encoding='utf8').read(); K = dict(re.findall(r"\['([\w-]+)', (\w+), \d+\]", idx)); S = {}
for f in glob.glob(V + '/motion-library/src/ram/*.tsx'):
    s = open(f, encoding='utf8').read(); P = [(m.start(), m[1]) for m in re.finditer(r'(?:export )?const (\w+): React\.FC', s)] + [(len(s), '')]
    for (a, c), (b, _) in zip(P, P[1:]): S[c] = s[a:b]
out = []
for c in C:
    code = S.get(K.get(c[0], ''), ''); t0, d = c[1], c[2]; sp = [(t - t0, st(w)) for t, w in A if t0 - .5 <= t <= t0 + d + 4]
    for m in re.finditer(r'(?:o=\{|a=\{|a: |opacity: )(?:ap|pop|lin)?\(?(?:t, )?([\d.]+)[^>]*?>([^<{]*[\u0621-\u064A][^<{]*)<', code):
        a, x = float(m[1]), m[2]
        if a > d: continue
        hit = [t for t, w in sp for q in x.split() if len(st(q)) >= 3 and st(q) == w]
        if hit and min(hit) - a > lim: out.append((round(min(hit) - a, 1), c[0], a, x.strip()[:46], round(min(hit), 1)))
print(len(out), 'labels stand before their word'); [print(f'{e:5} s early | {i:10} label at {a:5} word at {w:5} | {x}') for e, i, a, x, w in sorted(out, reverse=True)]
