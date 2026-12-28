"""Films of the second round (S114 S130 S136 S140 S143) cut on his words.  python cut_films.py [name ...]   -> motion-library/public_ram/vid/<name>.mp4, 30 fps, no sound. A piece = (file, from, to, seconds on screen or None, crop filter or '')."""
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); from ep import EP
import sys, os, json, subprocess; from concurrent.futures import ThreadPoolExecutor as TP
V = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../../../..'); O = V + '/motion-library/public_ram/vid/'; S = 'G:/Temp/ram/vid/'; E = V + '/projects/2026-12-07 youtube ramadanComputer/input/' + EP + '/'
W, H = 1120, 660; right = 'crop=1018:600:262:0'      # Pascaline from inside: only the two wheels that turn, with their number drums
F = {
 'pascal_add': [('pascal_in', 7.6, 15.0, 4.0, right), ('pascal_in', 17.0, 28.6, 3.0, right), ('pascal_in', 30.0, 42.4, 3.6, right), ('pascal_in', 42.4, 46.4, 2.0, right)],
 'crank': [('brunsviga', 42.0, 47.0, None, 'crop=640:377:0:40'), ('brunsviga', 49.0, 51.6, None, 'crop=640:377:0:40')],
 'odhner_n': [('odhner', 61.0, 68.0, 4.6, '')],
 'naqada': [('naqada', 21.2, 28.0, None, 'crop=1100:648:90:0')], 'fuwa_loom': [('fuwa', 23.2, 27.4, None, '')],
 'kilim': [('fuwa', 37.2, 40.6, None, ''), ('fuwa', 42.4, 45.8, None, '')],
 'loha': [('fuwa', 58.2, 62.0, None, '')],
 'punch': [('hollerith_hets', 128.4, 131.9, None, ''), ('hollerith_hets', 274.8, 277.8, None, ''), ('hollerith_hets', 281.0, 283.2, None, ''), ('hollerith_hets', 304.4, 306.4, None, ''), ('sorter_shirriff', 3.6, 6.4, None, '')],
 'flag': [('flag_full', 4.6, 7.4, None, 'V'), ('flag_full', 22.4, 24.0, None, 'V'), ('flag_full', 45.6, 47.4, None, 'V'), ('flag_full', 54.6, 56.6, None, 'VC'), ('flag_full', 59.9, 62.5, None, 'VC'), ('flag_full', 62.62, 63.62, 2.8, 'VC')]}      # VC = more contrast, so the printed flag can be seen
def size(f): return [int(x) for x in subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip().split(',')[:2]]
def one(n):
    P = F[n]; a = []; g = []; vert = P[0][4][:1] == 'V'; w, h = (810, 1440) if vert else (W, H)
    for i, (f, s, e, d, c) in enumerate(P):
        k = (d or e - s) / (e - s); a += ['-ss', f'{s:.3f}', '-t', f'{e - s:.3f}', '-i', S + f + '.mp4']; c = {'': '', 'V': '', 'VC': 'eq=contrast=1.5:brightness=-0.08,'}.get(c, c + ','); g.append(f'[{i}:v]{c}scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,crop={w}:{h},setpts=(PTS-STARTPTS)*{k:.5f},fps=30,trim=duration={(d or e - s):.4f},setpts=PTS-STARTPTS,format=yuv420p,setsar=1[v{i}]')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *a, '-filter_complex', ';'.join(g) + ';' + ''.join(f'[v{i}]' for i in range(len(P))) + f'concat=n={len(P)}:v=1[o]', '-map', '[o]', '-an', '-c:v', 'libx264', '-crf', '17', '-g', '15', '-preset', 'fast', O + n + '.mp4'], check=True); return n, round(sum((d or e - s) for _, s, e, d, _ in P), 2)
def reader():      # S114: his screen recording cut exactly like he cut the camera. second of the camera file = second of the recording + 27.41 (measured on his real monitor in the shot)
    K = 27.41; T = json.load(open(E + 'montage_work/ex/tl.json')); REC = E + 'screen recrod for the hand writing at the start of the episode.mp4'; A, B = 6.4, 24.74; a = []; g = []; tot = 0
    for p, q, s in T:
        x, y = max(p, A), min(q, B)
        if y - x < .02: continue
        i = len(g); r = s + (x - p) - K; a += ['-ss', f'{r:.4f}', '-t', f'{y - x:.4f}', '-i', REC]; tot += y - x
        g.append(f'[{i}:v]split[p{i}][q{i}];[p{i}]crop=650:950:36:46[l{i}];[q{i}]crop=528:950:992:0,crop=450:806:36:60,scale=530:950[r{i}];[l{i}][r{i}]hstack,setpts=PTS-STARTPTS,format=yuv420p,setsar=1[v{i}]')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *a, '-filter_complex', ';'.join(g) + ';' + ''.join(f'[v{i}]' for i in range(len(g))) + f'concat=n={len(g)}:v=1,fps=30[o]', '-map', '[o]', '-an', '-c:v', 'libx264', '-crf', '16', '-g', '15', '-preset', 'fast', O + 'reader2.mp4'], check=True); return 'reader2', round(tot, 3), len(g), 'pieces'
if __name__ == '__main__':
    want = sys.argv[1:] or [*F, 'reader2']
    with TP(3) as e: [print(r) for r in e.map(lambda n: reader() if n == 'reader2' else one(n), want)]
