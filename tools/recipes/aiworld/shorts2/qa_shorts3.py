"""QA of output/shorts/v3 (run from work/): per short = video/audio length, where the CTA starts (picture), and the CTA SOUND offset vs
its picture (cross-correlation of the final file's audio against cta_skydive_v4's own audio at that point; 0 ms = lips in sync, v2 note 9)."""
import glob, json, os, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else '../output/shorts/v3'; CTA = '../output/cta_skydive_v4.mp4'

def dur(p, s):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', s, '-show_entries', 'stream=duration', '-of', 'default=nk=1:nw=1', p], capture_output=True, text=True).stdout
    return float(r.strip() or 0)
def env(p, ss=0, t=None, sr=1000):
    cmd = ['ffmpeg', '-v', 'error', '-ss', str(ss)] + (['-t', str(t)] if t else []) + ['-i', p, '-vn', '-ac', '1', '-ar', '16000', '-f', 's16le', '-']
    x = np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.int16).astype(np.float32) / 32768
    hop = 16000 // sr; n = len(x) // hop
    e = np.log(np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1) + 1e-9) + 1e-4); return e - e.mean()

c = env(CTA, 0, 6)
for f in sorted(glob.glob(os.path.join(OUT, '*.mp4'))):
    v, a = dur(f, 'v:0'), dur(f, 'a:0')
    start = v - 8.6
    g = env(f, start - 0.4, 6.8)
    best, lag = -1e9, 0
    for k in range(0, 800):
        L = min(len(c), len(g) - k)
        if L < 3000: break
        s = float(np.dot(g[k:k + L], c[:L]))
        if s > best: best, lag = s, k
    print(f'{os.path.basename(f):32s} video {v:6.2f}  audio {a:6.2f}  diff {1000 * (a - v):+5.0f} ms   CTA sound vs picture {lag - 400:+4d} ms')
