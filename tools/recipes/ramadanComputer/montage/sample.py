"""Short film of the real timeline (his cut, colour, all layers, all sounds) for the style catalogue.  python sample.py <.prproj> <work dir> <out .mp4> <from>-<to> [...]      seconds of the timeline; a cut moves to the quietest place within half a second
python sample.py piece <.prproj> <work dir> <number> <from> <to>      (one piece, started by the line above)"""
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); from ep import EP
import sys, os, json, subprocess as sp, numpy as np; H_ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H_, 'tools']; from tracks import tracks; W, H, R = 1920, 1080, 48000
E = 'projects/2026-12-07 youtube ramadanComputer/input/' + EP + '/montage_media/'
def snd(f, a, d): return np.frombuffer(sp.run(['ffmpeg', '-v', 'error', '-ss', f'{a:.4f}', '-t', f'{d:.4f}', '-i', f, '-vn', '-ac', '2', '-ar', str(R), '-f', 'f32le', '-'], capture_output=True).stdout, 'float32').reshape(-1, 2)
def mix(D, a, b, only=None):
    x = np.zeros((round((b - a) * R), 2), 'float32')
    for k, v in D.items():
        if k[0] != 'A' or only and k not in only: continue
        for s, e, i, n, f in v:
            p, q = max(s, a), min(e, b)
            if q > p: y = snd(f, i + p - s, q - p); o = round((p - a) * R); y = y[:len(x) - o]; x[o:o + len(y)] += y
    return x
def layer(f, a):      # frames of a clip from second a, and whether it is see-through
    al = 'a' in sp.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=pix_fmt', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.split('p1')[0]; c = 4 if al else 3
    p = sp.Popen(['ffmpeg', '-v', 'error', '-ss', f'{a:.4f}', '-i', f, '-r', '30', '-f', 'rawvideo', '-pix_fmt', 'bgra' if al else 'bgr24', '-'], stdout=sp.PIPE, bufsize=W * H * c)
    while len(b := p.stdout.read(W * H * c)) == W * H * c: yield np.frombuffer(b, np.uint8).reshape(H, W, c)
def piece(P, S, n, a, b):
    from shot import shot
    D = tracks(P); N = round((b - a) * 30); b = a + N / 30; L = [[s, e, i, f] for k in ('V5', 'V6') for s, e, i, _, f in D[k] if s < b and e > a]; him = shot([list(c[:3]) for c in D['V1']], D['V1'][0][4], E + 'colour_series.cube', E + 'depth.png', a, N) if any(c[0] < b and c[1] > a for c in D['V1']) else None
    G = [(max(0, round((s - a) * 30)), round((min(e, b) - a) * 30), layer(f, i + max(0, a - s))) for s, e, i, f in L]; x = mix(D, a, b); r = np.linspace(0, 1, 960)[:, None]; x[:960] *= r; x[-960:] *= r[::-1]; x.astype('float32').tofile(f'{S}/{n}.f32')
    w = sp.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '20', '-preset', 'fast', '-pix_fmt', 'yuv420p', f'{S}/{n}.mp4'], stdin=sp.PIPE)
    for k in range(N):
        im = next(him) if him else np.zeros((H, W, 3), np.uint8)
        for p, q, g in G:
            y = next(g, None) if p <= k < q else None
            if y is None: continue
            if y.shape[2] == 3: im = y
            else: t = y[:, :, 3:].astype(np.float32) / 255; im = im * (1 - t) + y[:, :, :3] * t
        w.stdin.write(np.clip(im, 0, 255).astype(np.uint8).tobytes())
    w.stdin.close(); w.wait(); print(n, N, 'frames', flush=True)
if __name__ == '__main__':
    if sys.argv[1] == 'piece': piece(sys.argv[2], sys.argv[3], sys.argv[4], float(sys.argv[5]), float(sys.argv[6])); sys.exit()
    P, S, OUT = sys.argv[1:4]; os.makedirs(S, exist_ok=True); D = tracks(P); J = []
    def quiet(t): x = mix(D, t - .5, t + .5, ('A1', 'A2', 'A5')); e = np.array([np.sqrt((x[j:j + 2400] ** 2).mean()) for j in range(0, len(x) - 2400, 480)]); return t - .5 + (int(e.argmin()) * 480 + 1200) / R
    for n, q in enumerate(sys.argv[4:]): a, b = map(float, q.split('-')); J.append((str(n), round(quiet(a) * 30) / 30, round(quiet(b) * 30) / 30))
    print(J, flush=True); run = [sp.Popen([sys.executable, __file__, 'piece', P, S, n, str(a), str(b)]) for n, a, b in J[:4]]
    for j in J[4:]: run.pop(0).wait(); run.append(sp.Popen([sys.executable, __file__, 'piece', P, S, j[0], str(j[1]), str(j[2])]))
    [r.wait() for r in run]; x = np.concatenate([np.fromfile(f'{S}/{j[0]}.f32', 'float32').reshape(-1, 2) for j in J]); g = min(1, .89 / np.abs(x).max()); (x * g).tofile(S + '/all.f32'); open(S + '/l.txt', 'w').write(''.join(f"file '{j[0]}.mp4'\n" for j in J))
    sp.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', S + '/l.txt', '-f', 'f32le', '-ar', str(R), '-ac', '2', '-i', S + '/all.f32', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', OUT], check=True); print('SAMPLEDONE', round(len(x) / R, 2), 's, gain', round(20 * float(np.log10(g)), 1), 'dB')
