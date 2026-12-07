"""Scan screen recordings for what the BROWSER shows (address bar, tab titles, search suggestions, new-tab page) and flag
unwanted sites (adult sites, x.com / twitter, ...). Aly 2026-12-07: «هل ظهر اي موقع اباحي او x.com في السيرش او في ال last searched».

How: decode 2 fps, find Chrome frames by template-matching its back/forward/reload buttons (cut from a known Chrome frame),
OCR (Windows built-in OCR via winocr, en-US + ar-SA) the WHOLE Chrome frame whenever it changed (new-tab page: shortcut tiles +
«Continue with these tabs» list at the bottom), keep every text line with its second.
Usage: python -X utf8 browser_scan.py <template.png> <out.json> <video> [<video> ...]
"""
import json, re, subprocess, sys, pathlib
import numpy as np, cv2

W, H, FPS = 1920, 1080, 2
BAD = re.compile(r'porn|xxx|sex|xvideo|xnxx|xhamster|redtube|youporn|brazzers|onlyfans|chaturbate|stripchat|nsfw|hentai|nude|naked|'
                 r'erotic|adult|camgirl|milf|\bx\.com|twitter|سكس|نيك|اباحي|إباحي|عري|جنس', re.I)


def frames(f):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', str(f), '-vf', f'fps={FPS},scale={W}:{H},format=gray', '-f', 'rawvideo', '-'],
                         stdout=subprocess.PIPE)
    n = 0
    while True:
        b = p.stdout.read(W * H)
        if len(b) < W * H: break
        yield n / FPS, np.frombuffer(b, np.uint8).reshape(H, W)
        n += 1


def main():
    tpl = cv2.imread(sys.argv[1], cv2.IMREAD_GRAYSCALE)
    out = pathlib.Path(sys.argv[2])
    res = json.load(open(out, encoding='utf-8')) if out.exists() else {}
    import winocr
    from PIL import Image
    def ocr(g):
        im = Image.fromarray(g).convert('RGB')
        out = []
        for lang in ('en-US', 'ar-SA'):
            r = winocr.recognize_pil_sync(im, lang)
            out += [ln['text'] for ln in r.get('lines', [])]
        return out
    for f in sys.argv[3:]:
        key = pathlib.Path(f).stem
        if key in res: continue
        hits, last, chrome_s = [], None, 0.0
        for t, g in frames(f):
            top = g[:360]                                       # Chrome maximised or not: buttons are in the upper third
            m = cv2.matchTemplate(top, tpl, cv2.TM_CCOEFF_NORMED).max()
            if m < 0.75: last = None; continue
            chrome_s += 1 / FPS
            small = cv2.resize(g, (480, 270)).astype(np.int16)
            if last is not None and np.abs(small - last).mean() < 2.0: continue   # same page as the frame already read
            last = small
            lines = ocr(g)
            hits.append(dict(t=round(t, 1), lines=lines, bad=[x for x in lines if BAD.search(x)]))
            if hits[-1]['bad']: print(key, t, hits[-1]['bad'], flush=True)
        res[key] = dict(chrome_seconds=round(chrome_s), reads=hits)
        json.dump(res, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
        print(key, 'chrome', round(chrome_s), 's,', len(hits), 'reads,', sum(1 for h in hits if h['bad']), 'flagged', flush=True)


if __name__ == '__main__':
    main()
