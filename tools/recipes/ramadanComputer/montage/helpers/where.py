"""Which scene stands at a minute of the montage file, and where its code is.  python where.py 35:45 [20:58 ...]   (minutes as Premiere shows them in «ep1 montage.prproj»)"""
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)))); from ep import EP
import sys, os, re, json, glob
H = os.path.dirname(os.path.abspath(__file__)); V = os.path.abspath(H + '/../../../../..'); sys.path.insert(0, H + '/..'); sys.stdout.reconfigure(encoding='utf-8'); from plan import C
R = json.load(open(next(q for q in (V + '/projects/2026-12-07 youtube ramadanComputer/input/' + EP + '/montage_work/src/rows.json', V + '/projects/2026-12-07 youtube ramadanComputer/knowledge/transcripts/ep%02d/data/rows.json' % int(EP[2:])) if os.path.exists(q)))); P = {c[0]: c for c in C}; mm = lambda f: f'{f // 3600}:{f / 60 % 60:05.2f}'; src = open(V + '/motion-library/src/ram/index.tsx', encoding='utf8').read()
I = [(float(a), float(d), n) for a, d, n in re.findall(r"\[([\d.]+), ([\d.]+), '([\w.]+)'\]", re.search(r'export const INTRO: .*?;\n', open(V + '/motion-library/src/ram/Intro.tsx', encoding='utf8').read()).group(0))]
for q in sys.argv[1:]:
    m, s = q.split(':'); t = (int(m) * 60 + float(s)) * 60; hit = [r for r in R if r[0] <= t < r[1]] or sorted(R, key=lambda r: min(abs(r[0] - t), abs(r[1] - t)))[:2]; print(q, '' if any(r[0] <= t < r[1] for r in R) else '(no scene there, the nearest ones)')
    for a, b, n, tr, c in hit:
        k = re.search(r"\['" + re.escape(c) + r"', (\w+)", src); k = k.group(1) if k else '?'; f = next((os.path.basename(x) for x in glob.glob(V + '/motion-library/src/ram/*.tsx') if re.search(r'const ' + k + r'\b', open(x, encoding='utf8').read())), '?'); x = P.get(c)
        print(f'   {c} ({n}) {mm(a)} -> {mm(b)} | code: {k} in {f}' + (f' | starts at second {x[1]} of HIS cut, look.sh frame = {round((t - a) / 2)}, kind {x[5]}, marker {x[4]}' if x else '') + (' | intro shot: ' + next((z for w, d, z in I if w <= (t - a) / 60 < w + d), '?') if c == 'r-intro' else ''))
