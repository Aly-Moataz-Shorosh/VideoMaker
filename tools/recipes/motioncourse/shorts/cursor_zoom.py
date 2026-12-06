"""Review 3 (Aly 2026-12-06, C2/C4: «ال zoom ملوش علاقة بحركة ال cursor… الحركة مش عايزها عشوائية عايزها ليها معنى»):
zoom keys that FOLLOW THE MOUSE instead of drifting every 2 s.

track(clip)  -> the arrow cursor per 0.1 s (template match on the frame, peaks that also match on the clip's MEDIAN frame are UI icons
                like the toolbar arrow and are dropped; a lost cursor keeps its last place).
clicks(...)  -> the cursor stops and the screen changes right around it = a click (a gold ring is drawn there in the comp).
keys(...)    -> HOLD-style keys: the crop only moves when the mouse (+ the area it changes) leaves the inner 70 % of the box, then glides
                0.6 s to the new place. Close work (menu, value, small panel) = closer box; mouse + a far change (drag in the timeline,
                the viewer updates) = the wide box that shows both. Webcam corner never drives it.
python -X utf8 cursor_zoom.py <clip.mp4>   -> prints the track + keys (test)"""
import json, pathlib, subprocess, sys
import cv2, numpy as np

HERE = pathlib.Path(__file__).resolve().parent
TPL = cv2.imread(str(HERE / 'cursor_arrow.png'), 0)
SRCW, SRCH = 1920, 1080
AR = 1000 / 780                          # the course window box
WMAX = round(SRCH * AR)                  # 1385 = whole height
CACHE = pathlib.Path(r'E:/root/output/_claude/Aly Shorosh - Content Creator/automations/video-maker/projects/2026-10-20 youtube motionGraphics course/work/shorts/cursor')
STEP = 0.1


def frames(f, fps=10):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(f), '-vf', f'fps={fps},scale={SRCW}:{SRCH},format=gray', '-f', 'rawvideo', '-'],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, SRCH, SRCW)


def _peaks(img, k=4, thr=0.62):
    best = []
    for s in (1.0, 1.25, 0.85, 1.5):
        t = cv2.resize(TPL, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR)
        r = cv2.matchTemplate(img, t, cv2.TM_CCOEFF_NORMED)
        for _ in range(k):
            _, mx, _, loc = cv2.minMaxLoc(r)
            if mx < thr: break
            best.append((mx, loc[0] + 2 * s, loc[1] + 2 * s, s))       # tip of the arrow
            cv2.rectangle(r, (loc[0] - 12, loc[1] - 12), (loc[0] + 12, loc[1] + 12), -1, -1)
    return sorted(best, reverse=True)


def track(f, use_cache=True):
    f = pathlib.Path(f)
    CACHE.mkdir(parents=True, exist_ok=True)
    cf = CACHE / (f.parent.name + '_' + f.stem + '.json')
    if use_cache and cf.exists(): return json.load(open(cf))
    fr = frames(f)
    med = np.median(fr[:: max(1, len(fr) // 40)], axis=0).astype(np.uint8)
    out, last = [], None
    for i, img in enumerate(fr):
        pk = _peaks(img)
        got = None
        for sc, x, y, s in pk:
            xi, yi = int(x), int(y)
            # same spot also an arrow on the median frame AND the pixels did not change = a static UI icon, not the mouse
            y0, y1, x0, x1 = max(0, yi - 4), min(SRCH, yi + 22), max(0, xi - 4), min(SRCW, xi + 18)
            if np.abs(img[y0:y1, x0:x1].astype(int) - med[y0:y1, x0:x1].astype(int)).mean() < 6: continue
            if xi > 1340 and yi > 780: continue                 # his webcam corner (square or big circle)
            got = (round(x), round(y), round(sc, 2)); break
        if got: last = got
        out.append([round(i * STEP, 2), *(last[:2] if last else (None, None)), got[2] if got else 0])
    json.dump(out, open(cf, 'w'))
    return out


def clicks(f, tr):
    """cursor still for >= 0.3 s, then >= 1.5 % of a 360x260 box around it changes within 0.6 s -> a click at the change."""
    fr = frames(f, 10)
    out, lastc = [], -9
    for i in range(3, len(tr) - 6):
        t, x, y, sc = tr[i]
        if x is None or sc == 0: continue
        if any(tr[j][1] is None or abs(tr[j][1] - x) > 4 or abs(tr[j][2] - y) > 4 for j in range(i - 3, i + 1)): continue
        x0, y0 = max(0, x - 180), max(0, y - 100)
        a = fr[min(i, len(fr) - 1)][y0:y + 160, x0:x + 180].astype(int)
        for j in range(i + 1, min(i + 6, len(fr))):
            b = fr[j][y0:y + 160, x0:x + 180].astype(int)
            if (np.abs(b - a) > 30).mean() > 0.015:
                tc = tr[j - 1][0]
                if tc - lastc > 0.8: out.append(dict(t=round(tc, 2), x=x, y=y)); lastc = tc
                break
    return out


def _change_box(fr, i, j, min_frac=0.015):
    """box of what changed on screen between frames i and j (only BIG changes: a panel, the viewer, a menu; not a timecode)."""
    d = np.abs(fr[j][::4, ::4].astype(int) - fr[i][::4, ::4].astype(int)) > 28
    d[195:, 335:] = False                                        # webcam (bottom-right corner, 1/4 scale)
    d[257:, :] = False                                           # windows taskbar
    ys, xs = np.nonzero(d)
    if len(xs) < min_frac * d.size: return None
    xs, ys = xs * 4, ys * 4
    return (int(np.percentile(xs, 4)), int(np.percentile(ys, 4)), int(np.percentile(xs, 96)), int(np.percentile(ys, 96)))


CLOSE = 1040                                                     # closer box: small text readable, still some context


def keys(f, d, tr, keep=None):
    """HOLD-style keys: the box stays still while the mouse works inside it; it glides (0.6 s) only when the mouse (and the area it is
    changing) leaves the inner part of the box. CLOSE box when the mouse works in a small area for the next 1.5 s and nothing big changes
    elsewhere; the WIDE box (whole height) when the mouse travels far or a far panel changes because of it (drag -> viewer updates)."""
    fr = frames(f, 2)
    def box_for(roi, w):
        h = w / AR
        cx, cy = (roi[0] + roi[2]) / 2, (roi[1] + roi[3]) / 2
        return [float(np.clip(cx - w / 2, 0, SRCW - w)), float(np.clip(cy - h / 2, 0, SRCH - h)), float(w)]
    def inside(bx, roi, m):
        sx, sy, w = bx; h = w / AR
        return roi[0] >= sx + w * m and roi[2] <= sx + w * (1 - m) and roi[1] >= sy + h * m and roi[3] <= sy + h * (1 - m)
    ks, cur, last = [], None, -9.0
    for k in range(int(d / 0.5) + 1):
        t = k * 0.5
        fut = [p for p in tr if t <= p[0] < t + 1.5 and p[1] is not None]
        if not fut: continue
        xs, ys = [p[1] for p in fut], [p[2] for p in fut]
        roi = [min(xs) - 90, min(ys) - 70, max(xs) + 90, max(ys) + 100]
        ch = _change_box(fr, k, min(k + 2, len(fr) - 1)) if k < len(fr) - 1 else None
        if ch: roi = [min(roi[0], ch[0]), min(roi[1], ch[1]), max(roi[2], ch[2]), max(roi[3], ch[3])]
        if keep: roi = [min(roi[0], keep[0]), min(roi[1], keep[1]), max(roi[2], keep[2]), max(roi[3], keep[3])]   # C5: a panel that must stay on screen
        rw, rh = roi[2] - roi[0], roi[3] - roi[1]
        w = CLOSE if (rw * 1.2 <= CLOSE and rh * 1.2 * AR <= CLOSE) else WMAX
        if cur is None:
            cur = box_for(roi, w); ks.append(dict(t=0.0, sx=round(cur[0]), sy=round(cur[1]), sw=round(cur[2]))); last = 0.0; continue
        out = not inside(cur, roi, 0.0 if keep else 0.08)   # keep mode: the box already holds the panel, move only when the mouse really leaves it
        lvl = w != cur[2] and t - last >= 2.0 and (w == WMAX or not ch)
        if not (out or lvl): continue
        nb = box_for(roi, w if (out or lvl) else cur[2])
        if abs(nb[0] - cur[0]) < (100 if keep else 40) and abs(nb[1] - cur[1]) < 30 and abs(nb[2] - cur[2]) < 60: continue
        t0 = max(t - 0.1, ks[-1]['t'] + 0.05)
        ks.append(dict(t=round(t0, 2), sx=round(cur[0]), sy=round(cur[1]), sw=round(cur[2])))
        ks.append(dict(t=round(t0 + 0.6, 2), sx=round(nb[0]), sy=round(nb[1]), sw=round(nb[2])))
        cur, last = nb, t0
    if not ks: ks = [dict(t=0.0, sx=round((SRCW - WMAX) / 2), sy=0, sw=WMAX)]
    return ks


def bright_center(f, a, b, region):
    """C3: centre of the bright layer inside `region` (x0, y0, x1, y1) every 0.2 s between a and b (shot seconds) -> [[t, x, y]].
    The ink-drop layer is white on the black comp, its anchor point sits in its middle (Anchor Point 320,180 of 640x360)."""
    fr = frames(f, 5)
    x0, y0, x1, y1 = region
    out = []
    for i in range(int(a * 5), min(len(fr), int(b * 5) + 1)):
        m = fr[i][y0:y1, x0:x1] > 150
        ys, xs = np.nonzero(m[::2, ::2])
        if len(xs) < 50: continue
        out.append([round(i / 5, 2), int(x0 + 2 * (xs.min() + xs.max()) / 2), int(y0 + 2 * (ys.min() + ys.max()) / 2)])
    return out


if __name__ == '__main__':
    f = sys.argv[1]
    tr = track(f, use_cache=False)
    ok = sum(1 for p in tr if p[3] > 0)
    print('frames', len(tr), 'cursor seen', ok)
    for p in tr[::10]: print(p)
    d = len(tr) * STEP
    print('clicks', clicks(f, tr))
    print('keys', keys(f, d, tr))
