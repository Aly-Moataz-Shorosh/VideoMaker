"""His cuts and his markers out of his last saved project.   python timeline.py <ep1 edited.prproj> <work folder>  -> ex/tl.json [[start, end, in seconds of the recording], ...] and ex/marks.json [[second, length, name, comment], ...]"""
import sys, os, re, json, gzip, html; sys.path.insert(0, 'tools'); from body_on_timeline import clips, T
F, W = sys.argv[1:3]; os.makedirs(W + '/ex', exist_ok=True); c = clips(F); json.dump([[a / T, b / T, i / T] for a, b, i in c], open(W + '/ex/tl.json', 'w'))
x = gzip.open(F, 'rt', encoding='utf8').read(); D = {}; dec = json.JSONDecoder()
for m in re.finditer(r'\{(?:&quot;|")DVAMarker', x):
    d = dec.raw_decode(html.unescape(x[m.start():m.start() + 6000]))[0]['DVAMarker']; st = int(d.get('mStartTime', {}).get('ticks', 0)); D[d.get('mMarkerID', st)] = (st / T, int(d.get('mDuration', {}).get('ticks', 0)) / T, d.get('mName', ''), d.get('mComment', ''))
json.dump(sorted(D.values()), open(W + '/ex/marks.json', 'w', encoding='utf8'), ensure_ascii=False); print(len(c), 'clips, end', c[-1][1] / T, '|', len(D), 'markers')
