"""Ramadan ep1: the ten style examples, the colour look and the depth picture as layers in ONE montage file. python bench.py <ep1 folder> <new .prproj>
Reads `ep1 edited.prproj` (never written) + montage_media/. Tracks from the bottom: colour, depth, motion. Examples sit on their real second; intro / separator / outro stand after the end of the episode."""
import sys, os, json, subprocess, hashlib, gzip, re, soundfile as sf
sys.path.insert(0, 'tools'); from premiere_layers import build
E, OUT = (os.path.abspath(a) for a in sys.argv[1:3]); M = os.path.join(E, 'montage_media'); SRC = os.path.join(E, os.path.basename(E) + ' edited.prproj'); T = 254016000000
C = [('02_vox_60', 301.4), ('03_abstraction', 209.4), ('04_correction', 246.0), ('05_stones', 378.2), ('07_khedive', 1095.1), ('08_gear', 1270.6), ('09_open_question', 2053.6), ('01_intro', 2080), ('06_separator', 2093), ('10_outro', 2099)]
def frames(f): j = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=nb_frames,r_frame_rate,width,height', '-of', 'json', f], capture_output=True, text=True).stdout)['streams'][0]; assert j['r_frame_rate'] == '30/1' and (j['width'], j['height']) == (1920, 1080), f; return int(j['nb_frames'])
sha = lambda f: hashlib.sha256(open(f, 'rb').read()).hexdigest(); h0 = sha(SRC); END = round(2073.45 * 60)
L = [{'track': 0, 'at': 0, 'adjust': {'cube': os.path.join(M, 'colour_series.cube'), 'frames': END, 'label': 'COLOUR'}}, {'track': 1, 'at': 0, 'still': os.path.join(M, 'depth.png'), 'v': {'w': 1920, 'h': 1080}, 'frames': END}]
for n, at in C:
    v, a = (os.path.join(M, n + x) for x in ('.mov', '.wav')); i = sf.info(a); N = frames(v); assert i.samplerate == 48000 and i.channels == 2
    L.append({'track': 2, 'at': round(at * 60), 'video': v, 'v': {'w': 1920, 'h': 1080, 'tpf': T // 30, 'frames': N, 'tcf': 104}, 'sound': a, 'a': {'rate': 48000, 'samples': min(i.frames, N * 1600)}}); print(n, at, N, 'frames', round(i.frames / 48000, 2), 's sound')
print('new objects', build(SRC, OUT, 'ep01 ripple FINAL', L)); assert sha(SRC) == h0
rd = lambda f: gzip.decompress(open(f, 'rb').read()).decode('utf8'); x, y = rd(SRC), rd(OUT)
ids = set(re.findall(r'Object(?:U)?ID="([^"]+)"', y)); refs = re.findall(r'Object(?:U)?Ref="([^"]+)"', y); print('broken references', len([r for r in refs if r not in ids]))
tr = lambda z: re.findall(r'\n\t<(?:Video|Audio)ClipTrackItem .*?\n\t</(?:Video|Audio)ClipTrackItem>', z, re.S); a, b = tr(x), tr(y); print('his clips', len(a), 'all still there, unchanged:', all(q in set(b) for q in a))
mk = lambda z: re.findall(r'DVAMarker.*?</', z, re.S); print('markers', len(mk(x)), mk(x) == mk(y)[:len(mk(x))])
