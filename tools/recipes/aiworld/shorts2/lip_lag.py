"""Picture-vs-sound lag of a talking clip: mouth darkness (crop) per frame vs the voice envelope.
python -X utf8 scripts/lip_lag.py clip.mp4 x y w h [start dur]  -> lag ms (+ = the SOUND is late vs the lips, - = the sound comes BEFORE the lips)"""
import subprocess, sys
import numpy as np
f, x, y, w, h = sys.argv[1], *map(int, sys.argv[2:6])
ss = sys.argv[6] if len(sys.argv) > 6 else '0'; t = sys.argv[7] if len(sys.argv) > 7 else '30'
FPS = 50
raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', ss, '-t', t, '-i', f, '-vf', f'fps={FPS},crop={w}:{h}:{x}:{y},format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.float32)
dark = (fr < np.percentile(fr, 12)).mean((1, 2))                       # share of dark pixels = open mouth
mot = np.r_[0, np.abs(np.diff(fr, axis=0)).mean((1, 2))]              # mouth motion
a = subprocess.run(['ffmpeg', '-v', 'error', '-ss', ss, '-t', t, '-i', f, '-vn', '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout
s = np.frombuffer(a, np.int16).astype(np.float32) / 32768; hop = 16000 // FPS; n = min(len(s) // hop, len(fr))
env = np.sqrt((s[:n * hop].reshape(n, hop) ** 2).mean(1)); env = np.log(env + 1e-3)
for name, v in [('dark', dark[:n]), ('motion', mot[:n])]:
    v = (v - v.mean()) / (v.std() + 1e-9); e = (env - env.mean()) / (env.std() + 1e-9)
    best, lag = -1e9, 0
    for k in range(-20, 21):   # +-400 ms
        if k >= 0: c = float(np.dot(e[k:], v[:n - k])) / (n - k)
        else: c = float(np.dot(e[:n + k], v[-k:])) / (n + k)
        if c > best: best, lag = c, k
    print(f'{name:6s} lag {lag * 1000 // FPS:+d} ms  (corr {best:.2f})')
