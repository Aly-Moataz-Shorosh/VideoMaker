"""One example inside its real place in the episode: his cut + colour look + our layer + his voice + our sound -> 30 fps mp4 piece (review only).
python preview.py <S: folder with ex/tl.json, luts/ (natural.py), ex/m_*.npz> <phone original .mp4> <voice48.wav> <layers dir> <out dir> [audio = new sound on the same picture] <piece ...>"""
import sys, json, subprocess, numpy as np, soundfile as sf
sys.path.insert(0, 'tools'); from body_on_timeline import masks, behind; from shot import shot
S, rec, voice, L, O = sys.argv[1:6]; TL = json.load(open(S + '/ex/tl.json'))
# piece: (first second, last second, layer start, layer, 'opaque' | 'alpha' | 'behind', voice?)
P = {'r-vox': (300.3, 312.3, 301.4, 'opaque'), 'r-abstract': (208.6, 219.4, 209.4, 'opaque'), 'r-fix': (244.9, 253.3, 246.0, 'alpha'), 'r-stones': (377.6, 402.0, 378.2, 'behind'), 'r-khedive': (1094.6, 1106.6, 1095.1, 'opaque'), 'r-gear': (1269.9, 1278.6, 1270.6, 'opaque'), 'r-ask': (2053.0, 2062.6, 2053.6, 'opaque')}
W, H, R = 1920, 1080, 48000; AUDIO = 'audio' in sys.argv; REV = 10 ** (-6.5 / 20)      # one gain for the whole review film (his voice peaks over 0 dB); the layers themselves keep their level
def frames(f, pix, ch, vf=None):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', f] + (['-vf', vf] if vf else []) + ['-f', 'rawvideo', '-pix_fmt', pix, '-'], stdout=subprocess.PIPE, bufsize=W * H * ch)
    while len(b := p.stdout.read(W * H * ch)) == W * H * ch: yield np.frombuffer(b, np.uint8).reshape(H, W, ch)
def piece(n):
    a, b, at, mode = P[n]; N = round((b - a) * 30); k0 = round((at - a) * 30); lay = f"{L}/{n}.{'mp4' if mode == 'opaque' else 'mov'}"
    him = shot(TL, rec, S + '/luts/series.cube', S + '/luts/depth.png', a, N)
    x = np.zeros((round((b - a) * R), 2), 'float32'); info = sf.info(voice)      # his voice, cut like the timeline
    for s, e, i in TL:
        p, q = max(s, a), min(e, b)
        if q > p: v, _ = sf.read(voice, start=round((i + p - s) * info.samplerate), frames=round((q - p) * R), dtype='float32', always_2d=True); o = round((p - a) * R); v = v[:len(x) - o]; x[o:o + len(v)] += v
    fx, _ = sf.read(f'{L}/{n}.wav', dtype='float32', always_2d=True); o = round((at - a) * R); fx = fx[:len(x) - o]; x[o:o + len(fx)] += fx; sf.write(f'{O}/{n}_a.wav', x * REV, R, subtype='PCM_24')
    if AUDIO: subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{O}/{n}.mp4', '-i', f'{O}/{n}_a.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', f'{O}/{n}_.mp4'], check=True); import os; os.replace(f'{O}/{n}_.mp4', f'{O}/{n}.mp4'); print(n, 'sound only'); return
    w = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-i', f'{O}/{n}_a.wav', '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-shortest', f'{O}/{n}.mp4'], stdin=subprocess.PIPE)
    it = frames(lay, 'bgr24', 3) if mode == 'opaque' else frames(lay, 'bgra', 4); m = masks(f"{S}/ex/m_{n[2:]}.npz") if mode == 'behind' else None; used = 0
    for k in range(N):
        im = next(him)
        y = next(it, None) if k >= k0 else None
        if y is not None:
            used += 1
            if mode == 'opaque': im = y
            else:
                al = y[:, :, 3:].astype(np.float32) / 255
                if m: al = al * behind(m[0], m[1], min((k - k0) * 2, len(m[0]) - 1))[:, :, None]
                im = im * (1 - al) + y[:, :, :3] * al
        w.stdin.write(np.clip(im, 0, 255).astype(np.uint8).tobytes())
    w.stdin.close(); w.wait(); print(n, N, 'frames, layer frames used', used, flush=True)
for n in [q for q in sys.argv[6:] if q != 'audio']: piece(n)
