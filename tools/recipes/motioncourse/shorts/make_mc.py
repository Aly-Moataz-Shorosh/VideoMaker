"""Motion-course shorts (style 32 'keyframe-studio', Aly 2026-12-05) -> public clips + props_NN.json for composition `mc-short`.
python -X utf8 make_mc.py 11 21 ...     (no ids = all)     add --words to (re)transcribe the captions

Per short: voice pieces (hand list in mc_plan.PIECES, else the best automatic window without filler lines), edges in the
quiet valley next to the words, cut from the PUBLISHED episode file (picture + sound in one file = always in sync; offset of
every piece measured by cross-correlation against the full MP3), smart zoom keys from where the screen changes, a hook
sentence from later in the short played first, keyword pills, explainer scene windows, end card = episode thumbnail + QR."""
import json, re, subprocess, sys, pathlib
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
from mc_plan import PLAN, PIECES, HOOK, KWMAP
from pick_windows import sentences, score, FILL

ROOT = pathlib.Path(r'E:/root/output/_claude/Aly Shorosh - Content Creator/automations/video-maker')
P = ROOT / 'projects/2026-10-20 youtube motionGraphics course'
EPDIR = pathlib.Path(r'F:/_root/output/_claude/Aly Shorosh - Content Creator/automations/video-maker/projects/2026-10-20 youtube motionGraphics course/output/الحلقات_مضغوطة')
MP3 = P / 'input/2021-04-16 13-35-28.mp3'
CLOSING = P / 'output/episodes/2026-12-05 16-09-15.mp4'
PUB = ROOT / 'motion-library/public/projects/mcshorts'
WORK = P / 'work/shorts'
OFF = {int(k): v for k, v in json.load(open(WORK / 'ep_offsets.json')).items()}
FPS, GAP, HOOKGAP, ENDD = 30, 0.14, 0.45, 5.0
WIN_AR = 1000 / 780          # content box of the course window
NOHOOK = True                # Aly 2026-12-06: «شغل ال video بدون hook احسن» -> no hook, no rewind, no result-first scene
HOOK_ON = {'28', '32', '36', '29', '58'}  # ...except these: he liked the plain v1 hooks of 28 + 32, the repeater (B9/C9); review 3: 29 (C8) + 58 (C14) = the RESULT first
HOOKR = {'28': (18253.0, 18259.6), '32': (21045.3, 21048.3), '36': (24826.56, 24852.58)}   # pid -> (a, b) MP3 s of a hand hook (28/32 = the v1 hooks he liked, B21/B22)
HOOK_NOART = {'29', '36', '58'}  # review 3: the hook is the real screen result (no artboard over it)
NO_SCENE = {'09', '58'}        # C1: no explainer over a recording where he is doing something on screen
SCENE_KEY = {'46': '46r'}      # B11: 46 opens on «how rotoscoping is done» (frame by frame); 57 = the Roto Brush drawing
SCENE_T = {'46': 0.6}         # explainer start (s after the body start) when it must come first
NO_SECOND = True             # B5/B8: no second explainer drawing over a recording that already shows it


def run(cmd):
    r = subprocess.run(cmd, capture_output=True)
    if r.returncode: raise RuntimeError(r.stderr.decode('utf-8', 'ignore')[-800:])
    return r.stdout


def pcm(f, ss, d, sr=8000):
    return np.frombuffer(run(['ffmpeg', '-v', 'error', '-ss', f'{max(0, ss):.3f}', '-t', f'{d:.3f}', '-i', str(f), '-ac', '1', '-ar', str(sr), '-f', 's16le', '-']), np.int16).astype(np.float32)


def links():
    out = {}
    txt = (EPDIR / 'uploaded videos.txt').read_text(encoding='utf-8')
    for blk in re.split(r'\n-{3,}\s*\n', txt):
        L = [x.strip() for x in blk.strip().splitlines() if x.strip()]
        if len(L) >= 2: out[26 if L[0].lower().startswith('closing') else int(L[0])] = L[1]
    return out


def db_curve(a, b):
    """10-ms dB curve of the MP3 between a and b (seconds)."""
    x = pcm(MP3, a, b - a, 16000) / 32768
    n = len(x) // 160
    return 20 * np.log10(np.sqrt((x[: n * 160].reshape(n, 160) ** 2).mean(1)) + 1e-9)


def valley(t, lo, hi):
    """quietest 10-ms point between lo and hi (seconds) -> cut point."""
    d = db_curve(lo, hi)
    if not len(d): return t
    return lo + int(np.argmin(np.convolve(d, np.ones(5) / 5, 'same'))) / 100


FW = set('اه آه ام ماشي طيب تمام حلو يعني ايوه ايوة اوكي لا او صح كده بالظبط بالضبط الكلام حلو؟ تمام؟ صح؟ كده؟ ماشي؟ اه؟'.split())


def filler(t):
    ws = [w.strip('.?!؟،,') for w in t.split()]
    return len(ws) <= 5 and all(w in FW or w == '' for w in ws)


def pick(pid, ep, rng, kw):
    from script_v2 import PIECES2
    if pid in PIECES2: base = PIECES2[pid]
    elif pid in PIECES: base = PIECES[pid]
    else:
        S = sentences(*rng); best = None
        for i in range(len(S)):
            for j in range(i, len(S)):
                d = S[j]['b'] - S[i]['a']
                if d > 85: break
                if d >= 40:
                    sc = score(S[i:j + 1], kw)
                    if best is None or sc > best[0]: best = (sc, i, j)
        base = [(S[best[1]]['a'], S[best[2]]['b'])]
    # inside each base range: whole sentences, filler-only lines dropped, close sentences kept together
    out, raw = [], set()
    for pc in base:
        a, b = pc[0], pc[1]
        if len(pc) > 2 and pc[2] in ('raw', 'mute'):        # B14: a result that plays in silence (or a quiet click path) is kept whole
            out.append([a, b]); raw.add(len(out) - 1); continue
        S = [s for s in sentences(a - 0.3, b + 0.3) if not filler(s['t'])]
        cur = None
        for s in S:
            if cur and s['a'] - cur[1] < 1.2: cur[1] = s['b']
            else:
                if cur: out.append(cur)
                cur = [s['a'], s['b']]
        if cur: out.append(cur)
    # edges in the quiet valley just outside the words
    fin = []
    for i, (a, b) in enumerate(out):
        if i in raw: fin.append((round(a, 3), round(b, 3))); continue
        a2 = valley(a, a - 0.35, a - 0.02); b2 = valley(b, b + 0.05, b + 0.45)
        if b2 - a2 > 0.8: fin.append((round(a2, 3), round(b2, 3)))
    return fin


def ep_time(v, t):
    """MP3 second -> second in the episode file, re-measured locally (episodes may carry small edits)."""
    if v == 26: return t
    g = t - OFF[v]
    a = pcm(EPDIR / 'uploaded' / f'{v}.mp4', g, 6); b = pcm(MP3, t - 3, 12)
    if a.std() < 50: return g
    n = len(a) + len(b)
    c = np.fft.irfft(np.fft.rfft(b, 2 * n) * np.conj(np.fft.rfft(a, 2 * n)))[: len(b)]
    lag = np.argmax(c) / 8000 - 3          # episode window starts at mp3 (t + lag)
    return round(g - lag, 3) if abs(lag) < 2.5 else g


def cut(v, ea, eb, out):
    src = CLOSING if v == 26 else EPDIR / 'uploaded' / f'{v}.mp4'
    if out.exists(): return
    run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ea:.3f}', '-i', str(src), '-t', f'{eb - ea:.3f}', '-vf', 'scale=1920:1080,fps=30',
         '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', str(out)])


def zoom_keys(f, d):
    """where the screen changes -> crop boxes (source px, box aspect = the window). One key every 2 s, eased in the comp."""
    raw = run(['ffmpeg', '-v', 'error', '-i', str(f), '-vf', 'fps=4,scale=192:108,format=gray', '-f', 'rawvideo', '-'])
    fr = np.frombuffer(raw, np.uint8).reshape(-1, 108, 192).astype(np.float32)
    keys, prev = [], (960.0, 540.0, 1385.0)
    for k in range(0, max(1, int(d // 2) + 1)):
        seg = fr[k * 8: k * 8 + 9]
        if len(seg) < 2: break
        diff = np.abs(np.diff(seg, axis=0)).sum(0)
        diff[diff < 16] = 0
        diff[62:, 148:] = 0          # B3: his round webcam (bottom-right) never drives the zoom — the drawing / UI does
        tot = diff.sum()
        if tot < 160: cx, cy, sw = prev[0], prev[1], min(1385.0, prev[2] * 1.08)
        else:
            ys, xs = np.mgrid[0:108, 0:192]
            cx = float((diff * xs).sum() / tot) * 10; cy = float((diff * ys).sum() / tot) * 10
            sx = float(np.sqrt((diff * (xs * 10 - cx) ** 2).sum() / tot)); sy = float(np.sqrt((diff * (ys * 10 - cy) ** 2).sum() / tot))
            sw = float(np.clip(max(sx * 4.2, sy * 4.2 * WIN_AR), 820, 1385))
        sw = 0.55 * sw + 0.45 * prev[2]; cx = 0.6 * cx + 0.4 * prev[0]; cy = 0.6 * cy + 0.4 * prev[1]
        sh = sw / WIN_AR
        x0 = float(np.clip(cx - sw / 2, 0, 1920 - sw)); y0 = float(np.clip(cy - sh / 2, 0, 1080 - sh))
        keys.append(dict(t=round(k * 2.0, 2), sx=round(x0), sy=round(y0), sw=round(sw)))
        prev = (cx, cy, sw)
    return keys


def shot_view(pid, f, d):
    """review 3: how the course screen moves in this shot. 'cursor' (C2/C4/C5) = the box follows the mouse (cursor_zoom.py) + a halo on
    the mouse + a ring on every click, no push-in; 'still' (C7) = one fixed box for the whole shot, nothing moves; else the old smart zoom."""
    from script_v2 import ZMODE, KEEP2
    mode = ZMODE.get(pid)
    if mode == 'still':
        return dict(keys=[dict(t=0.0, sx=round((1920 - 1385) / 2), sy=0, sw=1385)], push=0)
    if mode == 'cursor':
        import cursor_zoom as cz
        tr = cz.track(f)
        ks = cz.keys(f, d, tr, KEEP2.get(pid))
        cur = [[p[0], p[1], p[2]] for p in tr if p[3] > 0 and p[0] <= d + 0.2]   # only where the arrow was really seen
        return dict(keys=ks, push=0, cur=cur[::2] if len(cur) > 1 else cur, clicks=cz.clicks(f, tr))
    return dict(keys=zoom_keys(f, d))


def apply_focus(pid, shots):
    """C3/C5: hand windows in SHORT seconds -> a fixed box (+ gold boxes / an anchor ring) that overrides the mouse keys inside them."""
    from script_v2 import FOCUS2
    import cursor_zoom as cz
    for fo in FOCUS2.get(pid, []):
        a, b = fo['a'], fo['b']
        for s in shots:
            s0, s1 = s['at'], s['at'] + s['d']
            if s1 <= a or s0 >= b: continue
            la, lb = max(0, a - s0), min(s['d'], b - s0)        # window in shot-local seconds
            if 'key' in fo:
                sx, sy, sw = fo['key']
                fk = dict(sx=sx, sy=sy, sw=sw)
                ks = [k for k in s['keys'] if k['t'] < la - 1.2 or k['t'] > lb + 0.65]   # keep times in order after the 0.6 s glide out
                before = [k for k in ks if k['t'] < la]; after = [k for k in ks if k['t'] > lb]
                prev = before[-1] if before else (s['keys'][0] if s['keys'] else dict(t=0, **fk))
                mid = ([dict(t=round(max(0, la - 0.6), 2), sx=prev['sx'], sy=prev['sy'], sw=prev['sw'])] if la > 0.6 else []) +                       [dict(t=round(la, 2), **fk), dict(t=round(lb, 2), **fk)]
                s['keys'] = before + mid + ([dict(t=round(lb + 0.6, 2), sx=after[0]['sx'], sy=after[0]['sy'], sw=after[0]['sw'])] + after if after else [])
            for bx in fo.get('boxes', []):
                s.setdefault('boxes', []).append(dict(t=round(la, 2), d=round(lb - la, 2), x=bx[0], y=bx[1], w=bx[2], h=bx[3]))
            if fo.get('ring'):
                s['rings'] = cz.bright_center(PUB.parent.parent / s['file'], la, lb, fo['ring'])
            for c in fo.get('clicks', []):
                if s0 <= c[0] < s1: s.setdefault('clicks', []).append(dict(t=round(c[0] - s0, 2), x=c[1], y=c[2]))


def kw_pills(words, body0):
    out, last = [], -9
    for w in words:
        if w['start'] < body0: continue
        for pat, term in KWMAP:
            if re.search(pat, w['w'], re.I):
                if w['start'] - last >= 2.6 and (not out or out[-1]['text'] != term):
                    out.append(dict(t=round(w['start'], 2), text=term)); last = w['start']
                break
    return out[:7]


def transcribe(wav, txt_hint):
    from faster_whisper import WhisperModel
    global _M
    if '_M' not in globals(): _M = WhisperModel('large-v3-turbo', device='cpu', compute_type='int8')
    aud = np.frombuffer(run(['ffmpeg', '-v', 'error', '-i', str(wav), '-ac', '1', '-ar', '16000', '-f', 's16le', '-']), np.int16).astype(np.float32) / 32768
    segs, _ = _M.transcribe(aud, language='ar', word_timestamps=True, vad_filter=False, beam_size=5,
                            initial_prompt='شرح After Effects باللهجة المصرية. ' + txt_hint)
    return [dict(w=w.word.strip(), start=round(w.start, 2), end=round(w.end, 2)) for s in segs for w in s.words if w.word.strip()]


def hook_from_words(pid, pieces, kw, v=0):
    """Review 1 (Aly 2026-12-06): every short gets a SPOKEN hook. The transcript sentences are too long in some shorts, so cut a
    2.2-6.5 s phrase between two pauses (>= 0.28 s) out of the Whisper words of the no-hook layout, in the second half, most keywords."""
    cache = WORK / f'hookw_{pid}.json'          # computed once from the NO-hook layout (the words file changes after)
    if cache.exists():
        c = json.load(open(cache, encoding='utf-8')); return tuple(c) if c else None
    wf = WORK / f'words_{pid}.json'
    if not wf.exists(): return None
    words = json.load(open(wf, encoding='utf-8'))
    lay, t = [], 0.0                      # no-hook layout: piece i plays at t_i
    for a, b in pieces: lay.append((t, a, b)); t += (b - a) + GAP
    total = t
    def piece_of(x):
        return next(((t0, a, b) for t0, a, b in lay if t0 <= x <= t0 + (b - a)), None)
    best = None
    for i in range(len(words)):
        if i and words[i]['start'] - words[i - 1]['end'] < 0.28: continue
        for j in range(i, len(words)):
            d = words[j]['end'] - words[i]['start']
            if d > 6.5: break
            if d < 2.2: continue
            if j + 1 < len(words) and words[j + 1]['start'] - words[j]['end'] < 0.28: continue
            s0, s1 = words[i]['start'], words[j]['end']
            pc = piece_of(s0)
            if not pc or s1 > pc[0] + (pc[2] - pc[1]) or s0 < total * 0.4: continue
            txt = ' '.join(w['w'] for w in words[i:j + 1])
            sc = sum(txt.count(k) for k in kw) * 3 + (j + 1 - i) / d + (1 if d >= 3 else 0)
            if best is None or sc > best[0]: best = (sc, pc[1] + s0 - pc[0], pc[1] + s1 - pc[0], txt)
    if not best:
        json.dump(None, open(cache, 'w')); return None
    print(pid, 'hook from words:', best[3])
    a, b = best[1], best[2]
    h = (a - 0.12, b + 0.15) if v == 26 else (valley(a, a - 0.25, a - 0.02), valley(b, b + 0.05, b + 0.3))
    json.dump(h, open(cache, 'w')); return h


def build(pid, redo_words=False):
    row = next(r for r in PLAN if r[0] == pid)
    _, v, title, rng, typ, kw = row
    from script_v2 import TITLE2, PILLS2
    title = TITLE2.get(pid, title)
    od = PUB / pid; od.mkdir(parents=True, exist_ok=True)
    if v == 26:
        pieces = json.load(open(WORK / 'closing_pieces.json'))
    else:
        pieces = pick(pid, v, rng, kw)
    # hook = the most "topic-dense" 2.2-6 s sentence in the second half of the short
    hook = None
    allS = [s for a, b in pieces for s in sentences(a, b)] if v != 26 else []
    mid = sum(b - a for a, b in pieces) / 2
    acc, best = 0, None
    for s in allS:
        acc_s = s['a']
        d = s['b'] - s['a']
        if 2.0 <= d <= 7.5:
            sc = sum(s['t'].count(k) for k in kw) * 3 + s['n'] / d
            cum = sum(min(b, s['a']) - a for a, b in pieces if a < s['a'])
            if cum >= mid * 0.45 and (best is None or sc > best[0]): best = (sc, s)
    if best: hook = (valley(best[1]['a'], best[1]['a'] - 0.3, best[1]['a'] - 0.02), valley(best[1]['b'], best[1]['b'] + 0.05, best[1]['b'] + 0.4))
    if pid in HOOKR: hook = HOOKR[pid]
    from script_v2 import HOOK2
    if pid in HOOK2: hook = HOOK2[pid]
    if not hook and not NOHOOK: hook = hook_from_words(pid, pieces, kw, v)
    if NOHOOK and pid not in HOOK_ON: hook = None
    voice, shots, t = [], [], 0.0
    hooks = ([hook] if hook and not isinstance(hook[0], (list, tuple)) else list(hook or []))   # C9: a hook can be several ranges
    nh = len(hooks)
    from script_v2 import MUTE2, ZMODE, FOCUS2
    muted = {i for i, (a, b) in enumerate(pieces) if any(m0 - 0.05 <= a and b <= m1 + 0.05 for m0, m1 in MUTE2.get(pid, []))}
    seq = [('hook%s' % ('' if i == 0 else i), h) for i, h in enumerate(hooks)] + [('p%d' % i, p) for i, p in enumerate(pieces)]
    for name, (a, b) in seq:
        ea = ep_time(v, a) if v != 26 else a; eb = ea + (b - a)
        name = f'{name}_{int(round(ea * 10))}'
        f = od / f'{name}.mp4'
        cut(v, ea, eb, f)
        d = round(b - a, 3)
        rel = f'projects/mcshorts/{pid}/{name}.mp4'
        voice.append(dict(file=rel, at=round(t, 3), d=d))
        if name.startswith('p') and int(name[1:].split('_')[0]) in muted: voice[-1]['vol'] = 0
        shots.append(dict(file=rel, at=round(t, 3), d=d, src=round(ea, 2), **shot_view(pid, f, d)))
        last_hook = name.startswith('hook') and len([x for x in voice if '/hook' in x['file']]) == nh
        t += d + (HOOKGAP if last_hook else GAP)
    body0 = (voice[nh]['at'] if nh else 0.0)
    apply_focus(pid, shots)
    hook = bool(nh)
    total = t - GAP + 0.3
    # captions: transcribe the voice exactly as it plays
    wfile, sfile = WORK / f'words_{pid}.json', WORK / f'words_{pid}.sig'
    sig = json.dumps([[v['file'], v['at']] for v in voice])
    if redo_words or not wfile.exists() or not sfile.exists() or sfile.read_text() != sig:
        def mixwav(wav, idx, t0, t1):
            inputs, flt = [], []
            for n, i in enumerate(idx):
                vv = voice[i]
                inputs += ['-i', str(PUB.parent.parent / vv['file'])]
                mv = ',volume=0' if vv.get('vol', 1) == 0 else ''        # C13: a picture-only piece (muted promo) adds no words
                dl = int((vv['at'] - t0) * 1000)
                flt.append(f'[{n}:a]aresample=16000{mv},adelay={dl}|{dl},apad=whole_dur={t1 - t0:.2f}[a{n}]')
            flt.append(''.join(f'[a{n}]' for n in range(len(idx))) + f'amix=inputs={len(idx)}:normalize=0,atrim=0:{t1 - t0:.2f}[o]')
            run(['ffmpeg', '-v', 'error', '-y', *inputs, '-filter_complex', ';'.join(flt), '-map', '[o]', '-ac', '1', str(wav)])
            return wav
        def tx(wav, idx, t0, t1):
            return [dict(w=w['w'], start=round(w['start'] + t0, 2), end=round(w['end'] + t0, 2)) for w in transcribe(mixwav(wav, idx, t0, t1), title)]
        if nh:   # review 3: hook + body in ONE pass made Whisper hallucinate («نحن نقوم بتقديمه» over reel 20) -> the hook alone, then the
            # body alone starting at its own 0 s (exactly the audio of the approved no-hook version)
            words = [w for w in tx(WORK / f'voice_{pid}_hook.wav', range(nh), 0.0, body0) if w['start'] < body0 - 0.05]
            words += tx(WORK / f'voice_{pid}.wav', range(nh, len(voice)), body0, total)
        else:
            words = tx(WORK / f'voice_{pid}.wav', range(len(voice)), 0.0, total)
        json.dump(words, open(wfile, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
        sfile.write_text(sig)
    words = json.load(open(wfile, encoding='utf-8'))
    words = [w for w in words if not (w['start'] < body0 and w['w'].strip('.،') == 'موسيقى')]
    from script_v2 import CAPFIX2                 # hand fixes of misheard caption words ('' = drop a word nobody can read for sure)
    for bad, good in CAPFIX2.get(pid, []):
        for w in words:
            if w['w'].strip('.،') == bad: w['w'] = good
    words = [w for w in words if w['w']]   # Whisper's [music] tag in a hook, not a word
    pills = kw_pills(words, body0 + 0.5)
    if pid in PILLS2:                          # hand pills on an MP3 second -> short time through the voice pieces
        pv = voice[nh:]
        pills = []
        for t, text in PILLS2[pid]:
            for (a, b), vv in zip(pieces, pv):
                if a - 0.5 <= t <= b: pills.append(dict(t=round(vv['at'] + max(0, t - a), 2), text=text)); break
            else: print(pid, 'pill outside the pieces:', t, text)
    # explainer scene windows: hook (result first) + one or two inserts in the body, never in the last 6 s
    bodyd = total - body0
    # no hook sentence -> visual hook: the scene's result + the hook text over the first 3 s of the body
    scenes = [dict(t=0.0, d=round(body0, 2), phase=9)] if hook and pid not in HOOK_NOART else []
    s1 = body0 + SCENE_T.get(pid, max(3.0 if hook else 9.0, bodyd * 0.18))
    from script_v2 import SCENE_MP3
    if pid in SCENE_MP3:                      # C12: the explainer opens on an MP3 second (through the voice pieces)
        s1 = next(vv['at'] + max(0, SCENE_MP3[pid] - a) for (a, b), vv in zip(pieces, voice[nh:]) if a - 0.5 <= SCENE_MP3[pid] <= b)
    if pid not in NO_SCENE: scenes.append(dict(t=round(s1, 2), d=7.0, phase=1, **({'scene': SCENE_KEY[pid]} if pid in SCENE_KEY else {})))
    if bodyd > 48 and not NO_SECOND:
        s2 = body0 + bodyd * 0.62
        if s2 + 6.5 < total - 6 and s2 > s1 + 14: scenes.append(dict(t=round(s2, 2), d=6.5, phase=2))
    from script_v2 import LIST2
    if pid in LIST2:                           # B26: a numbered list on the artboard the WHOLE short, the item he talks about lit
        pv = voice[nh:]
        items = []
        for it in LIST2[pid]:
            tt, text = it[0], it[1]
            at = next((vv['at'] + max(0, tt - a) for (a, b), vv in zip(pieces, pv) if a - 0.5 <= tt <= b), None)
            if at is None: print(pid, 'list item outside the pieces:', tt, text); continue
            items.append(dict(t=round(at - body0, 2), text=text, **({'sub': it[2]} if len(it) > 2 else {})))
        from script_v2 import LISTEND2
        lend = total
        if pid in LISTEND2:                    # C13: the list ends here -> the course screen goes big for the demo he shows
            lend = next(vv['at'] + max(0, LISTEND2[pid] - a) for (a, b), vv in zip(pieces, pv) if a - 0.5 <= LISTEND2[pid] <= b)
        scenes = [dict(t=round(body0, 2), d=round(lend - body0, 2), phase=1, scene=pid + 'L', items=items)]
        pills = []
    L = links()
    qr = od / 'qr.png'
    if not qr.exists():
        import qrcode
        q = qrcode.QRCode(border=1, box_size=12); q.add_data(L[v]); q.make(fit=True); q.make_image(fill_color='#140f33', back_color='white').save(qr)
    thumb = f'projects/mcshorts/thumbs/video_{v:02d}.jpg'
    sfx = [dict(t=round(s['t'], 2), file='sfx/whoosh_2.wav', vol=0.22) for s in scenes if s['t'] > 0]
    sfx += [dict(t=round(s['t'] + s['d'], 2), file='sfx/whoosh_1.wav', vol=0.18) for s in scenes if s['t'] > 0]
    sfx += [dict(t=p['t'], file='sfx/ding.wav', vol=0.12) for p in pills]
    if hook: sfx += [dict(t=round(body0 - 0.42, 2), file='sfx/swoop_down.wav', vol=0.3), dict(t=0.15, file='sfx/pop_2.wav', vol=0.25)]
    sfx.append(dict(t=round(total, 2), file='sfx/magic.wav', vol=0.2))
    props = dict(id=pid, ep=v, typ=typ, title=title, hook=HOOK.get(pid, ''), hookD=round(body0, 2), hookShow=round(body0, 2) if hook else 0, hookLook='plain', voice=voice, shots=shots, scenes=scenes,
                 words=words, pills=pills, sfx=sfx, end=dict(at=round(total, 2), d=ENDD, thumb=thumb, qr=f'projects/mcshorts/{pid}/qr.png', url=L[v]),
                 duration=round(total + ENDD, 2))
    json.dump(props, open(WORK / f'props_{pid}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(pid, f'{props["duration"]:.1f}s', len(pieces), 'pieces', 'hook' if hook else 'no-hook', len(pills), 'pills')


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    ids = args or [r[0] for r in PLAN]
    (PUB / 'thumbs').mkdir(parents=True, exist_ok=True)
    for v in range(1, 27):
        src = P / 'output/episodes' / ('uploaded/video_%02d.jpg' % v if v <= 25 else 'video_26_closing.jpg')
        dst = PUB / 'thumbs' / f'video_{v:02d}.jpg'
        if not dst.exists(): run(['ffmpeg', '-v', 'error', '-y', '-i', str(src), '-vf', 'scale=1280:-2', '-q:v', '3', str(dst)])
    for pid in ids:
        try: build(pid, '--words' in sys.argv)
        except Exception as e: print(pid, 'FAILED', e)
