"""His picture (with the series colour, like Premiere) at any seconds of the timeline.  python still.py <out dir> <second> [...]   -> <out dir>/s_<second>.jpg   python still.py sheet <out.jpg> <cols> <width> <second> [...]"""
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); from ep import EP
import sys, os, json, numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from shot import shot; from concurrent.futures import ThreadPoolExecutor as TP
E = 'projects/2026-12-07 youtube ramadanComputer/input/' + EP + '/'; TL = json.load(open(E + 'montage_work/ex/tl.json')); M = E + 'montage_media/'; CACHE = 'G:/Temp/ram/stills'; os.makedirs(CACHE, exist_ok=True)
def one(t):
    f = f'{CACHE}/s_{float(t):.2f}.jpg'
    if not os.path.exists(f): im = next(iter(shot(TL, E + '20261226_180219.mp4', M + 'colour_series.cube', M + 'depth.png', float(t), 1))); cv2.imwrite(f, im, [1, 93])
    return f
if __name__ == '__main__':
    if sys.argv[1] == 'sheet':
        o, c, w = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); T = sys.argv[5:]
        with TP(4) as e: F = list(e.map(one, T))
        h = w * 9 // 16; S = np.zeros((h * -(-len(F) // c), w * c, 3), np.uint8)
        for i, f in enumerate(F): im = cv2.resize(cv2.imread(f), (w, h), interpolation=cv2.INTER_AREA); cv2.putText(im, T[i], (6, 22), 0, .6, (0, 255, 255), 2); S[i // c * h:i // c * h + h, i % c * w:i % c * w + w] = im
        cv2.imwrite(o, S, [1, 88])
    else:
        with TP(4) as e: print(list(e.map(one, sys.argv[2:])))
