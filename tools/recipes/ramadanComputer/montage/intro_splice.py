"""The intro is one long clip: render ONLY the shots that changed and splice them between the old ones (ProRes, every frame is whole, nothing is encoded twice).
python intro_splice.py <bundle> <old order .json> <clip .mov> shot shot ...     old order = [[second, length, name], ...] of the clip that exists; the new order is read from Intro.tsx. The old clip is kept beside clips_old."""
import sys, re, json, math, os, subprocess, shutil, time
V = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../../../..'); B, OLD, CLIP, *CH = sys.argv[1:]; W = 'G:/Temp/ram/tmp/splice/'; os.makedirs(W, exist_ok=True)
PART = {q.split(':')[0]: tuple(map(int, re.split('[-+]', q.split(':')[1]))) for q in CH if ':' in q}; CH = [q for q in CH if ':' not in q]      # shot:a-b = only its frames a..b-1 are new (same length as before); shot:a-b+c = after them the old clip goes on from its frame c (the shot gets shorter or longer)
s = open(V + '/motion-library/src/ram/Intro.tsx', encoding='utf8').read(); NEW = [(float(a), float(d), n) for a, d, n in re.findall(r"\[([\d.]+), ([\d.]+), '([\w.]+)'\]", re.search(r'export const INTRO: .*?;\n', s).group(0))]; END = int(re.search(r"'r-intro', Intro, (\d+)", open(V + '/motion-library/src/ram/index.tsx', encoding='utf8').read()).group(1))
count = lambda f: int(subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v', '-show_entries', 'stream=nb_read_frames', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip().strip(','))
def cuts(L, end): f = [math.ceil(a * 30 - 1e-6) for a, _, _ in L] + [end]; return {n: (f[i], f[i + 1]) for i, (_, _, n) in enumerate(L)}
o = json.load(open(OLD)); N0 = count(CLIP); C0, C1 = cuts(o, N0), cuts(NEW, END); parts = []; env = {**os.environ, 'RB': B, 'CONC': os.environ.get('CONC', '10'), 'TEMP': W, 'TMP': W}
for a, d, n in NEW:
    f0, f1 = C1[n]
    if n in PART:
        a, b, *c = PART[n]; g0, g1 = C0[n]; b = min(b, f1 - f0); c = c[0] if c else b; assert g1 - g0 - c == f1 - f0 - b, (n, g1 - g0 - c, f1 - f0 - b); t = time.time(); cut = lambda x, k, o: subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{math.ceil(x / 30 * 1e6 - 1e-3) / 1e6:.6f}', '-i', CLIP, '-frames:v', str(k), '-an', '-c:v', 'copy', o], check=True); P = []
        if a: cut(g0, a, f'{W}{n}_1.mov'); P.append((f'{W}{n}_1.mov', a))
        subprocess.run(['node', 'src/ram/render.mjs', 'clip', 'r-intro', f'{W}{n}_2.mp4', 'opaque', str(f0 + a), str(f0 + b - 1)], cwd=V + '/motion-library', env=env, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{W}{n}_2.mp4', '-an', '-c:v', 'prores_ks', '-profile:v', '2', '-vendor', 'apl0', '-pix_fmt', 'yuv422p10le', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', f'{W}{n}_2.mov'], check=True); P.append((f'{W}{n}_2.mov', b - a))
        if b < f1 - f0: cut(g0 + c, f1 - f0 - b, f'{W}{n}_3.mov'); P.append((f'{W}{n}_3.mov', f1 - f0 - b))
        for q, k in P: assert count(q) == k, (q, count(q), k)
        parts += [f"file '{q}'" for q, _ in P]; print(n, 'frames', a, b, 'rendered in', round(time.time() - t), 's', flush=True); continue
    if n in CH or n not in C0:
        t = time.time(); subprocess.run(['node', 'src/ram/render.mjs', 'clip', 'r-intro', f'{W}{n}.mp4', 'opaque', str(f0), str(f1 - 1)], cwd=V + '/motion-library', env=env, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{W}{n}.mp4', '-an', '-c:v', 'prores_ks', '-profile:v', '2', '-vendor', 'apl0', '-pix_fmt', 'yuv422p10le', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', f'{W}{n}.mov'], check=True); print(n, 'rendered', f1 - f0, 'frames in', round(time.time() - t), 's', flush=True)
    else:
        g0, g1 = C0[n]; assert g1 - g0 == f1 - f0, (n, 'length changed', g1 - g0, f1 - f0); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{math.ceil(g0 / 30 * 1e6 - 1e-3) / 1e6:.6f}', '-i', CLIP, '-frames:v', str(g1 - g0), '-an', '-c:v', 'copy', f'{W}{n}.mov'], check=True)
    k = count(f'{W}{n}.mov'); assert k == f1 - f0, (n, k, f1 - f0); parts.append(f"file '{W}{n}.mov'")
open(W + 'l.txt', 'w').write('\n'.join(parts)); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', W + 'l.txt', '-c', 'copy', W + 'r-intro.mov'], check=True); k = count(W + 'r-intro.mov'); assert k == END, (k, END)
shutil.move(CLIP, 'G:/Temp/ram/clips_old/r-intro_' + time.strftime('%H%M') + '.mov'); shutil.move(W + 'r-intro.mov', CLIP); json.dump([list(q) for q in NEW], open(CLIP[:-4] + '_order.json', 'w')); print('SPLICED', k, 'frames')
