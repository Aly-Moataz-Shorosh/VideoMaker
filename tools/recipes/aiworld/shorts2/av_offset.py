"""Offset between a generated talking video's own audio and the voice we sent (envelope cross-correlation).
python -X utf8 scripts/av_offset.py gen.mp4 voice.mp3  -> prints offset ms (+ = the video's audio is LATE vs our voice) and lengths."""
import subprocess, sys
import numpy as np

def env(p, sr=1000):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vn', '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    hop = 16000 // sr; n = len(x) // hop
    e = np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1) + 1e-9)
    return np.log(e + 1e-4)

a, b = env(sys.argv[1]), env(sys.argv[2])
a, b = a - a.mean(), b - b.mean()
L = min(len(a), len(b))
best, lag = -1e9, 0
for k in range(-400, 401):
    if k >= 0: s = float(np.dot(a[k:L], b[:L - k]))
    else: s = float(np.dot(a[:L + k], b[-k:L]))
    if s > best: best, lag = s, k
print(f'offset {lag} ms   gen {len(a) / 1000:.2f}s  voice {len(b) / 1000:.2f}s')
