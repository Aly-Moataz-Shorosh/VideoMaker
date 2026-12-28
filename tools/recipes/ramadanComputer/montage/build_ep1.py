"""Episode 1, the whole montage in ONE Premiere 2020 file: python build_ep1.py <new .prproj>
His file `ep1 edited.prproj` is only read. Gaps are opened first (intro at his marker, 7 separators) the way Track Select Forward does it, proved, then the layers go on new tracks:
picture from the bottom: COLOUR, DEPTH, MOTION (his markers), IDEAS (mine, names start with idea_). Sound: effects of motion, effects of ideas, VOICES (intro people, Chahine), MUSIC (intro, outro)."""
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); from ep import EP
import sys, os, json, subprocess, hashlib, gzip, re, shutil, soundfile as sf
H_ = os.path.dirname(os.path.abspath(__file__)); V = os.path.abspath(H_ + '/../../../..'); sys.path[:0] = [H_, V + '/tools']
from premiere_layers import build; from ripple import ripple, new_time, prove; from plan import C, SEP; from prj import Prj, F
E = os.path.join(V, 'projects', '2026-12-07 youtube ramadanComputer', 'input', EP); M = os.path.join(E, 'montage_media'); SRC = os.path.join(E, EP + ' edited.prproj'); T = 254016000000; OUT = os.path.abspath(sys.argv[1]); CL, SN = 'G:/Temp/ram/clips/', 'G:/Temp/ram/snd/'
def frames(f): j = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=nb_frames,r_frame_rate,width,height', '-of', 'json', f], capture_output=True, text=True).stdout)['streams'][0]; assert j['r_frame_rate'] == '30/1' and (j['width'], j['height']) == (1920, 1080), f; return int(j['nb_frames'])
sha = lambda f: hashlib.sha256(open(f, 'rb').read()).hexdigest(); h0 = sha(SRC)
name = lambda i, tr: ('idea_' + (i[2:] if i[:2] == 'i-' else i)) if tr == 'idea' else {}.get(i, i)
def put(src, dst):      # finished clips live in montage_media (his folder of the episode), named so he finds them
    if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src): shutil.copy2(src, dst)
    return dst
import re as _re; IN = int(_re.search(r"'r-intro', Intro, (\d+)", open(V + '/motion-library/src/ram/index.tsx', encoding='utf8').read()).group(1)) * 2; MISS = []; gaps = [(4362, IN, 'intro')] + [(round(t * 60), 180, f'sep{n}') for t, n, _ in SEP]; END = round(2073.45 * 60); base = os.path.join(E, '_rippled_tmp.prproj')      # beside his file, so the relative paths stay true; removed at the end
if os.path.exists(base): os.remove(base)
ripple(SRC, base, gaps, add_markers=[(4362, 'intro here')]); print('PROOF:', prove(SRC, base, gaps))
at = lambda sec: new_time(round(sec * 60), gaps); start = {g[2]: g[0] + sum(q[1] for q in gaps if q[0] < g[0]) for g in gaps}; end = new_time(END, gaps); L = []; ROW = []
def layer(tr, a, clip, snd, nm):
    if not os.path.exists(CL + clip + '.mov'): MISS.append(clip); return
    v = put(CL + clip + '.mov', os.path.join(M, nm + '.mov')); w = put(SN + snd + '.wav', os.path.join(M, nm + '.wav')); n = frames(v); i = sf.info(w); assert i.samplerate == 48000 and i.channels == 2
    L.append({'track': tr, 'at': a, 'video': v, 'v': {'w': 1920, 'h': 1080, 'tpf': T // 30, 'frames': n, 'tcf': 104}, 'sound': w, 'a': {'rate': 48000, 'samples': min(i.frames, n * 1600)}}); ROW.append((a, a + n * 2, nm, tr, clip))
def alone(tr, a, snd): w = put(SN + snd + '.wav', os.path.join(M, snd + '.wav')); i = sf.info(w); L.append({'track': tr, 'at': a, 'sound': w, 'a': {'rate': 48000, 'samples': i.frames // 800 * 800}})
total = end + 1272 * 2
L += [{'track': 0, 'at': 0, 'adjust': {'cube': os.path.join(M, 'colour_series.cube'), 'frames': end, 'label': 'COLOUR'}}, {'track': 1, 'at': 0, 'still': os.path.join(M, 'depth.png'), 'v': {'w': 1920, 'h': 1080}, 'frames': end}]
layer(2, start['intro'], 'r-intro', 'r-intro', EP + '_intro'); alone(4, start['intro'], 'intro_voices'); alone(5, start['intro'], 'intro_music')
for t, n, s in SEP: layer(2, start[f'sep{n}'], f'sep{n}', f'sep{n}', f'sep{n}')
for c in C: k = 3 if c[4] == 'idea' else 2; layer(k, at(c[1]), c[0], c[0], name(c[0], c[4]))
alone(4, at(1839.9), 'chahine_voice'); layer(2, end, 'r-outro', 'r-outro', EP + '_outro'); alone(5, end, 'outro_music')
for a, b in zip(sorted(ROW), sorted(ROW)[1:]):
    if a[1] > b[0] and a[3] == b[3]: print('OVERLAP on a track', a, b)
for a, b, n, tr, c in ROW:      # no layer may run over an opened gap
    for g in gaps:
        if n[:3] != 'sep' and n != EP + '_intro' and a < start[g[2]] < b: print('RUNS INTO A GAP', n, g[2])
if os.path.exists(OUT): os.remove(OUT)
print('NOT RENDERED YET:', MISS); print('new objects', build(base, OUT, 'ep01 ripple FINAL', L)); assert sha(SRC) == h0
y = gzip.decompress(open(OUT, 'rb').read()).decode('utf8'); ids = set(re.findall(r'Object(?:U)?ID="([^"]+)"', y)); print('broken references', len([r for r in re.findall(r'Object(?:U)?Ref="([^"]+)"', y) if r not in ids]), '· layers', len(L), '· length', round(total / 60, 1), 's =', f'{total // 3600}:{total // 60 % 60:02d}')
missing = [p for p in set(re.findall(r'<FilePath>([A-Z]:[^<]+)</FilePath>', y)) if not os.path.exists(p.replace('&amp;', '&'))]; print('missing files', missing); json.dump(sorted(ROW), open('G:/Temp/ram/rows.json', 'w')); json.dump(sorted(ROW), open(os.path.join(E, 'montage_work', 'src', 'rows.json'), 'w'))
os.remove(base)
