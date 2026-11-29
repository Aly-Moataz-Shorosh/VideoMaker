"""Shorts v2 (Aly's shorts review 2026-11-28, review_shorts_notes.md) — shared helpers for the hand-authored vertical shorts
(comp ai-world-vshort2, motion-library/src/aiworld/VShort12.tsx).
A short = pieces of the v11 timeline (v11 seconds) + items on OUTPUT seconds. Helpers:
  Short(pieces) -> .t(v11_second) output time, .w(word, after=0) output time of a spoken word, .words (captions)
  card/icon/hub/link/... item makers; lens(src) clip length (for loops); check(items) = OVERLAP LAW count (must be 0).
Run nothing here; see shorts2_props.py."""
import json, os, subprocess, re
WORK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.normpath(os.path.join(WORK, '../../../motion-library/public'))
W = sorted(json.load(open(os.path.join(WORK, 'words_v11_real.json'), encoding='utf-8')), key=lambda w: w['a'])
V5 = 'projects/aiworld/v6/v5/'; LG = lambda n: 'projects/aiworld/v6/logos/' + n; S2 = 'projects/aiworld/shorts2/'
_len = {}
def lens(src):
    if src not in _len:
        p = os.path.join(PUB, src)
        _len[src] = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout or 0)
    return _len[src]

def norm(s): return re.sub(r'[.،,:؟?!«»"]+', '', s)

class Short:
    def __init__(self, pieces):
        # a piece = (a, b) of the v11 mix, (a, b, 'voice') = the voice stem only (no sfx), (a, b, '<file>') = another sound file (no v11 words)
        self.pieces, o = [], 0.0
        for pc in pieces:
            a, b = pc[0], pc[1]; d = dict(a=round(a, 3), b=round(b, 3), o=round(o, 3))
            if len(pc) > 2: d['src'] = pc[2]
            self.pieces.append(d); o += b - a
        self.dur = round(o, 3)
        self.words = []
        for pc in self.pieces:
            if pc.get('src') not in (None, 'voice'): continue
            for w in W:
                if w['a'] >= pc['a'] - 0.05 and w['a'] < pc['b'] - 0.05 and w['b'] <= pc['b'] + 0.25:
                    self.words.append(dict(a=round(max(pc['o'], pc['o'] + w['a'] - pc['a']), 3), b=round(pc['o'] + w['b'] - pc['a'], 3), w=w['w']))
    def t(self, v):
        for pc in self.pieces:   # exact piece first (pieces can touch: 707.45-713.40 then 713.42-..)
            if pc['a'] <= v <= pc['b']: return round(pc['o'] + v - pc['a'], 3)
        for pc in self.pieces:
            if pc['a'] - 0.3 <= v <= pc['b'] + 0.3: return round(pc['o'] + v - pc['a'], 3)
        raise ValueError(f'v11 second {v} not in the short')
    def w(self, word, after=0.0, nth=1):
        k = 0
        for x in self.words:
            if x['a'] >= after - 0.01 and norm(word) in norm(x['w']):
                k += 1
                if k == nth: return x['a']
        raise ValueError(f'word {word!r} not found after {after}')

def _base(k, at, out=None, **kw):
    d = dict(k=k, at=round(at, 3), **kw)
    if out is not None: d['out'] = round(out, 3)
    return d
def card(x, y, w, src, at, out=None, ar=16 / 9, h=None, label=None, skip=None, loop=True, **kw):
    d = _base('card', at, out, x=x, y=y, w=w, src=src, ar=ar, **kw)
    if h: d['h'] = h
    if label: d['label'] = label
    if re.search(r'\.(mp4|webm|mov)$', src):
        if skip is not None: d['skip'] = skip
        L = lens(src)
        if loop and L > 0.5: d['len'] = round(L - (skip or 0) - 0.05, 3)
    return d
def icon(x, y, at, out=None, emo=None, logo=None, size=110, label=None, **kw):
    d = _base('icon', at, out, x=x, y=y, size=size, **kw)
    if emo: d['emo'] = emo
    if logo: d['logo'] = logo
    if label: d['label'] = label
    return d
def hub(x, y, text, at, out=None, **kw): return _base('hub', at, out, x=x, y=y, text=text, **kw)
def link(x1, y1, x2, y2, at, out=None, **kw): return _base('link', at, out, x1=x1, y1=y1, x2=x2, y2=y2, **kw)
def stamp(x, y, at, out=None, **kw): return _base('stamp', at, out, x=x, y=y, **kw)
def num(x, y, n, at, out=None, **kw): return _base('num', at, out, x=x, y=y, n=n, **kw)
def text(x, y, s, at, out=None, **kw): return _base('text', at, out, x=x, y=y, text=s, **kw)
def wave(x, y, at, out=None, **kw): return _base('wave', at, out, x=x, y=y, **kw)

# ---------- the OVERLAP LAW: boxes of everything visible at the same time must not touch ----------
def box(d):
    k = d['k']
    if d.get('full') or d.get('nobox'): return None   # full-frame picture = the background of that moment
    if k == 'card':
        w = d['w']; h = d.get('h') or w / d.get('ar', 16 / 9); lab = 0
        if d.get('label'): lab = 10 + 40 * (1 + len(d['label']) * d.get('ls', 30) * 0.55 // max(w, 220))
        return (d['x'] - w / 2, d['y'] - h / 2, d['x'] + w / 2, d['y'] + h / 2 + lab)
    if k == 'icon':
        s = d.get('size', 110); lw = len(d.get('label', '')) * d.get('ls', 30) * 0.55
        w = max(s, min(400, lw)); lab = 0 if not d.get('label') else 10 + 40 * (1 + lw // 400)
        return (d['x'] - w / 2, d['y'] - s / 2, d['x'] + w / 2, d['y'] + s / 2 + lab)
    if k == 'hub':
        sz = d.get('size', 40); w = len(d['text']) * sz * 0.55 + 70 + (sz * 1.4 if d.get('emo') or d.get('logo') else 0); h = sz * 1.9 + 10
        return (d['x'] - w / 2, d['y'] - h / 2, d['x'] + w / 2, d['y'] + h / 2)
    if k == 'num':
        s = d.get('size', 62) / 2 + 4; return (d['x'] - s, d['y'] - s, d['x'] + s, d['y'] + s)
    if k == 'text':
        sz = d.get('size', 34); w = min(960, len(d['text']) * sz * 0.55); return (d['x'] - w / 2, d['y'] - sz * 0.7, d['x'] + w / 2, d['y'] + sz * 0.8)
    if k == 'wave': return (d['x'] - d.get('w', 420) / 2, d['y'] - d.get('h', 120) / 2, d['x'] + d.get('w', 420) / 2, d['y'] + d.get('h', 120) / 2)
    if k == 'steps':
        n = d.get('n', 11); s = d.get('size', 62) * 1.18; g = d.get('gap', 20); W_ = n * s + (n - 1) * g
        return (d['x'] - W_ / 2, d['y'] - s / 2, d['x'] + W_ / 2, d['y'] + s / 2)
    if k == 'page': return (d['x'] - d.get('w', 760) / 2, d['y'], d['x'] + d.get('w', 760) / 2, d['y'] + 70 + len(d['lines']) * d.get('size', 34) * 1.6 + (40 if d.get('head') else 0))
    if k == 'typed': sz = d.get('size', 28); return (d['x'] - d.get('w', 760) / 2, d['y'] - 10, d['x'] + d.get('w', 760) / 2, d['y'] + 60 + sz * 1.45 * d.get('rows', 3) + 20)
    if k == 'phone': w = d.get('w', 340); h = w * 16 / 9; return (d['x'] - w / 2 - 14, d['y'] - h / 2 - 14, d['x'] + w / 2 + 14, d['y'] + h / 2 + 14 + (50 if d.get('label') else 0))
    if k == 'lines': return (d['x'] - d.get('w', 260) / 2, d['y'], d['x'] + d.get('w', 260) / 2, d['y'] + d.get('n', 5) * 22)
    if k == 'window': return (d['x'] - d.get('w', 360) / 2, d['y'] - d.get('h', 500) / 2, d['x'] + d.get('w', 360) / 2, d['y'] + d.get('h', 500) / 2 + 50)
    if k == 'bar':
        if d.get('dir') == 'v': w = d.get('w', 150); return (d['x'] - w / 2, d['base'] - d.get('h', 500) * d['val'] - 160, d['x'] + w / 2, d['base'] + 90)
        return (d['x0'] - 600, d['y'] - 40, d['x0'], d['y'] + 40)   # rtl: grows to the left of x0
    return None   # links, stamps: drawn on purpose over things

BGFACE_BOX = (370, 360, 710, 800)   # the twin's face (head + neck) when he fills the frame under the dark layer: nothing may sit on it
def check(items, dur, cam=None, safe=(50, 300, 1030, 1460), name='', face=None, bgface=False):
    """count overlaps between items visible at the same time (0.2 s steps) + items outside the safe area while on screen"""
    bad = set(); out = set()
    def cy(t):
        y = 0
        for c in (cam or []):
            if t >= c[0]: y = c[1]
        return y
    t = 0.0
    while t < dur:
        y0 = cy(t)
        vis = [(i, box(d)) for i, d in enumerate(items) if box(d) and d['at'] <= t < d.get('out', 1e9) - 0.15]
        vis = [(i, b) for i, b in vis if b[3] - y0 > 0 and b[1] - y0 < 1920]   # scrolled away by the camera = not on screen
        moving = any(c[0] - 0.05 <= t <= c[0] + 1.0 for c in (cam or []))
        fixed = []
        if face: fixed.append((face['x'] - face['r'] - 8, face['y'] - face['r'] - 8 + y0, face['x'] + face['r'] + 8, face['y'] + face['r'] + 8 + y0))
        if bgface: fixed.append((BGFACE_BOX[0], BGFACE_BOX[1] + y0, BGFACE_BOX[2], BGFACE_BOX[3] + y0))
        for i, b in ([] if moving else vis):   # while the camera walks, things slide past the circle on purpose (they fade out)
            for F in fixed:
                if b[0] < F[2] and F[0] < b[2] and b[1] < F[3] and F[1] < b[3]: bad.add((i, -1))
        moving = any(c[0] - 0.05 <= t <= c[0] + 1.0 for c in (cam or []))   # the camera is walking: things slide through the edges on purpose
        for i, b in ([] if moving else vis):
            if b[0] < safe[0] - 1 or b[2] > safe[2] + 1 or b[1] - y0 < safe[1] - 1 or b[3] - y0 > safe[3] + 1: out.add(i)
        for a in range(len(vis)):
            for c in range(a + 1, len(vis)):
                (i, A), (j, B) = vis[a], vis[c]
                if A[0] < B[2] - 2 and B[0] < A[2] - 2 and A[1] < B[3] - 2 and B[1] < A[3] - 2: bad.add((i, j))
        t += 0.2
    nm = lambda j: 'FACE' if j < 0 else f'#{j} {items[j]["k"]} {items[j].get("label") or items[j].get("text") or items[j].get("src", "")[-30:]}'
    for i, j in sorted(bad): print(f'  OVERLAP {name}: {nm(i)}  x  {nm(j)}')
    for i in sorted(out): print(f'  OUTSIDE {name}: #{i} {items[i]["k"]} {box(items[i])}')
    return len(bad) + len(out)

# ---------- the talking face circle ----------
FACES = json.load(open(os.path.join(WORK, 'props_v11.json'), encoding='utf-8'))['faces']
FACE_R = 150   # v3 (Aly v2 notes 17/23/30/42/43/54/64): a BIGGER circle and a WIDER frame (face + shoulders), never only the face
FACE_XY = dict(x=1080 - 40 - FACE_R, y=60 + FACE_R, r=FACE_R)
def twin_face(src, dur, start=0, skip=0, **kw):
    """the HeyGen portrait twin made on THIS short's voice: one segment, in sync from output `start`"""
    d = dict(FACE_XY, zoom=1.75, fy=0.315, segs=[dict(src=src, **{'from': start}, dur=round(dur, 3), skip=skip)]); d.update(kw); return d
def batch_face(s, gap=1.0, fill=None):
    """v11's lip-synced HeyGen batch windows (16:9 S4g look) mapped onto the short; gaps <= `gap` s are bridged by the previous window.
    Returns (face props or None, covered share)."""
    segs = []
    for pc in s.pieces:
        for f in FACES:
            if 'batch' not in f['src']: continue
            a, b = max(pc['a'], f['from']), min(pc['b'], f['from'] + f['dur'])
            if b - a < 0.05: continue
            segs.append(dict(src=f['src'], **{'from': round(pc['o'] + a - pc['a'], 3)}, dur=round(b - a, 3), skip=round(f.get('skip', 0) + a - f['from'], 3), ar=16 / 9))
    segs.sort(key=lambda g: g['from'])
    cov = sum(g['dur'] for g in segs) / s.dur if s.dur else 0
    out = []
    for g in segs:   # bridge small holes: the previous window plays on
        if out and g['from'] - (out[-1]['from'] + out[-1]['dur']) <= gap: out[-1]['dur'] = round(g['from'] - out[-1]['from'], 3)
        elif not out and g['from'] <= gap: g = {**g, 'skip': max(0, round(g['skip'] - g['from'], 3)), 'dur': round(g['dur'] + g['from'], 3), 'from': 0}
        out.append(g)
    if out and s.dur - (out[-1]['from'] + out[-1]['dur']) <= gap: out[-1]['dur'] = round(s.dur - out[-1]['from'], 3)
    holes = (out[0]['from'] if out else s.dur) + sum(max(0, b['from'] - (a['from'] + a['dur'])) for a, b in zip(out, out[1:])) + (s.dur - (out[-1]['from'] + out[-1]['dur']) if out else 0)
    if fill == 'hide' and out:   # shorts v3 review note 2 (04): no still frame — the circle leaves while he is silent, back when he talks
        return dict(FACE_XY, bz=1.95, hide=True, segs=[{**g, 'fy': 0.505} for g in out]), round(cov, 3)
    if fill and out:   # holes (no speech: a song/book plays) = a still frame of him, mouth closed — the circle never leaves
        t, filled = 0.0, []
        for g in out:
            if g['from'] - t > 0.04: filled.append(dict(img=fill, **{'from': round(t, 3)}, dur=round(g['from'] - t, 3), skip=0, ar=16 / 9))
            filled.append(g); t = g['from'] + g['dur']
        if s.dur - t > 0.04: filled.append(dict(img=fill, **{'from': round(t, 3)}, dur=round(s.dur - t, 3), skip=0, ar=16 / 9))
        out, holes = filled, 0
    return (dict(FACE_XY, bz=1.95, segs=[{**g, 'fy': 0.505} for g in out]) if out and holes < 0.05 else None), round(cov, 3)

def snap(a, b, pa=0.10, pb=0.18):
    """a piece on whole words: from the first word that starts at/after a to the last word that ends by b (like shorts_cut.py)"""
    ws = [w for w in W if w['a'] >= a - 0.25 and w['b'] <= b + 0.25]
    A = max(ws[0]['a'] - pa, (max([w['b'] for w in W if w['b'] <= ws[0]['a']] or [0])) + 0.02)
    nxt = [w['a'] for w in W if w['a'] >= ws[-1]['b']]
    B = min(ws[-1]['b'] + pb, (nxt[0] - 0.02) if nxt else 1e9)
    return round(A, 3), round(B, 3)
