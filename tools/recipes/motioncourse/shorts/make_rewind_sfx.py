"""VHS tape REWIND sound for the ◀◀ after the hook (Aly 2026-12-06: «اعمل صوت الترجيع بتاع الشريط»).
Per short: button click + motor whine gliding up with flutter + tape hiss + the hook voice itself played BACKWARDS and 5x fast
(like a tape rewinding over the speech) + the stop click. -> motion-library/public/projects/mcshorts/<id>/rewind.wav (0.55 s)
python -X utf8 make_rewind_sfx.py [ids]   (also patches work/shorts/props_NN.json: swoop_down -> rewind.wav at hookD - 0.5)"""
import json, pathlib, subprocess, sys
import numpy as np
from scipy.io import wavfile
HERE = pathlib.Path(__file__).resolve().parent
ROOT = pathlib.Path(r'E:/root/output/_claude/Aly Shorosh - Content Creator/automations/video-maker')
PUBR = ROOT / 'motion-library/public'
WORK = ROOT / 'projects/2026-10-20 youtube motionGraphics course/work/shorts'
SR, D = 48000, 0.55
rng = np.random.default_rng(7)


def lp(x, a):  # one-pole low-pass, a = 0..1
    y = np.zeros_like(x); s = 0.0
    for i, v in enumerate(x): s += a * (v - s); y[i] = s
    return y


def click(n0, out, gain=0.6):
    k = np.arange(int(0.035 * SR)) / SR
    thunk = np.sin(2 * np.pi * 115 * k) * np.exp(-k * 90)
    tick = rng.standard_normal(len(k)) * np.exp(-k * 900)
    tick = tick - lp(tick, 0.3)
    seg = gain * (0.8 * thunk + 0.5 * tick)
    e = min(len(out), n0 + len(seg)); out[n0:e] += seg[: e - n0]


def base():
    n = int(D * SR); tt = np.arange(n) / SR
    out = np.zeros(n)
    click(0, out)
    # motor whine: glide 480 -> 2100 Hz in 0.12 s, then wobble (flutter 11 Hz), a few harmonics
    f = np.where(tt < 0.12, 480 + (2100 - 480) * (tt / 0.12) ** 0.7, 2100 * (1 + 0.05 * np.sin(2 * np.pi * 11 * tt)))
    ph = 2 * np.pi * np.cumsum(f) / SR
    wh = sum(np.sin(h * ph) / h for h in range(1, 6))
    env = np.clip(tt / 0.025, 0, 1) * np.clip((0.5 - tt) / 0.05, 0, 1)
    wh *= env * (0.75 + 0.25 * np.sin(2 * np.pi * 33 * tt))
    hiss = rng.standard_normal(n); hiss = (hiss - lp(hiss, 0.35)) * env * 0.35
    out += 0.22 * wh + hiss
    click(int(0.5 * SR), out, 0.45)
    return out


def garble(src, a, d):
    """the hook voice reversed, 5x fast (tape speed-up raises the pitch) -> mono float, 0.47 s."""
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(src), '-ss', '0', '-t', f'{d:.3f}', '-ac', '1', '-af',
                        f'areverse,asetrate={SR * 5},aresample={SR},highpass=f=300', '-f', 's16le', '-ar', str(SR), '-'], capture_output=True)
    x = np.frombuffer(r.stdout, np.int16).astype(np.float64) / 32768
    n = int(0.47 * SR); x = np.pad(x, (0, max(0, n - len(x))))[:n]
    e = np.clip(np.arange(n) / (0.03 * SR), 0, 1) * np.clip((n - np.arange(n)) / (0.06 * SR), 0, 1)
    return x * e


def make(pid):
    pf = WORK / f'props_{pid}.json'
    p = json.load(open(pf, encoding='utf-8'))
    H = p['hookD']
    if H <= 0: print(pid, 'no hook'); return
    out = base()
    v0 = p['voice'][0]
    g = garble(PUBR / v0['file'], 0, v0['d'])
    out[int(0.03 * SR): int(0.03 * SR) + len(g)] += 0.9 * g / max(1e-6, np.abs(g).max())
    out = out / max(1e-6, np.abs(out).max()) * 0.8
    rel = f'projects/mcshorts/{pid}/rewind.wav'
    wavfile.write(PUBR / rel, SR, (out * 32767).astype(np.int16))
    p['sfx'] = [s for s in p['sfx'] if 'swoop_down' not in s['file'] and 'rewind' not in s['file']]
    p['sfx'].append(dict(t=round(H - 0.5, 2), file=rel, vol=0.55))
    json.dump(p, open(pf, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(pid, 'rewind ok')


if __name__ == '__main__':
    ids = sys.argv[1:] or sorted(f.stem[6:] for f in WORK.glob('props_*.json'))
    for pid in ids: make(pid)
