"""Every sound that plays while nothing moves in its scene (Aly, S121 S128).  python silent_picture.py [clip ...]   -> EMPTY = the screen has nothing on it yet, STILL = something stands there but does not move. Window -0.15 .. +0.30 s round the sound. Read only."""
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)))); from ep import EP
import sys, os, json, subprocess, numpy as np
from concurrent.futures import ThreadPoolExecutor as TP
H = os.path.dirname(os.path.abspath(__file__)); V = os.path.abspath(H + '/../../../../..'); sys.path.insert(0, H + '/..'); sys.stdout.reconfigure(encoding='utf-8'); from importlib import import_module; S = import_module('sounds_' + EP)
R = {r[4]: r for r in json.load(open(V + '/projects/2026-12-07 youtube ramadanComputer/input/' + EP + '/montage_work/src/rows.json'))}; mm = lambda f: f'{int(f) // 3600}:{f / 60 % 60:05.2f}'
def look(q):
    k, e = q; t = float(e[0]); a = max(0, t - .15); n = int((t + .30 - a) * 30) + 1
    d = subprocess.run(['ffmpeg', '-v', 'error', '-threads', '2', '-ss', f'{a:.3f}', '-i', f'G:/Temp/ram/clips/{k}.mov', '-frames:v', str(n), '-vf', 'scale=192:108:flags=area', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-'], capture_output=True).stdout
    f = np.frombuffer(d, np.uint8).reshape(-1, 108, 192, 4).astype(np.float32); al = f[..., 3:] / 255; p = f[..., :3] * al
    if len(f) < 2: return None
    if al.max() < .06: return 'EMPTY', k, t, e
    mv = max(int((np.abs(np.diff(p, axis=0)).max(-1) > 6).sum((1, 2)).max()), int((np.abs(np.diff(al[..., 0], axis=0)) > .03).sum((1, 2)).max())); return ('STILL', k, t, e) if mv < 3 else None
if __name__ == '__main__':
    want = sys.argv[1:]; [R.setdefault(k, (0, 0, k)) for k in S.CLIPS]; J = [(k, e) for k, E in S.CLIPS.items() if os.path.exists(f'G:/Temp/ram/clips/{k}.mov') and not k.startswith(('r-intro',)) and (not want or k in want) for e in E]
    with TP(4) as x: out = [q for q in x.map(look, J) if q]
    print(len(J), 'sounds checked,', len(out), 'without movement')
    for kind, k, t, e in sorted(out, key=lambda q: R[q[1]][0] + q[2] * 60): print(kind, mm(R[k][0] + t * 60), k, round(t, 2), e[1], e[2])
