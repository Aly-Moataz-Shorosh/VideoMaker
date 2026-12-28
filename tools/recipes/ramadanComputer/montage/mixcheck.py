"""How loud is the whole timeline (his voice + every sound track, added like Premiere's master)?  python mixcheck.py <.prproj>   read only; about 3 minutes (the phone file is 11 GB)
Prints LUFS, the highest peak and every second that goes over 0 dB = would be cut flat in the exported file."""
import sys, os, subprocess, numpy as np, soundfile as sf; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from tracks import tracks
sys.stdout.reconfigure(encoding='utf-8'); R = 48000; D = tracks(sys.argv[1]); A = {k: v for k, v in D.items() if k[0] == 'A'}; N = round(max(c[1] for v in A.values() for c in v) * R) + R; M = np.zeros((N, 2), 'float32'); Z = {}; TOP = {}
def load(f):
    if f not in Z: Z[f] = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vn', '-ac', '2', '-ar', str(R), '-f', 'f32le', '-'], capture_output=True).stdout, 'float32').reshape(-1, 2)
    return Z[f]
for k, v in sorted(A.items()):
    top = 0
    for a, b, i, n, f in v:
        x = load(f)[round(i * R):round(i * R) + round((b - a) * R)]; o = round(a * R); M[o:o + len(x)] += x; top = max(top, float(np.abs(x).max()) if len(x) else 0)
    TOP[k] = round(20 * np.log10(max(top, 1e-9)), 1); print(k, 'added', flush=True)
print('highest peak of each track (dB):', TOP); p = np.abs(M).max(1); s = p[:N // R * R].reshape(-1, R).max(1); over = np.where(s > 1)[0]
print('whole episode peak', round(20 * np.log10(p.max()), 1), 'dB | samples over 0 dB:', int((p > 1).sum()), '| seconds touched:', len(over), 'of', len(s)); print('worst:', [(f'{t // 60:02d}:{t % 60:02d}', round(20 * float(np.log10(s[t])), 1)) for t in over[np.argsort(-s[over])][:15]])
q = subprocess.run(['ffmpeg', '-hide_banner', '-f', 'f32le', '-ar', str(R), '-ac', '2', '-i', '-', '-af', 'ebur128=peak=sample', '-f', 'null', '-'], input=M.tobytes(), capture_output=True).stderr.decode(); print(q[q.rindex('Summary'):])
