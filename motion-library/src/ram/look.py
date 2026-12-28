"""Stills of transparent scenes on HIS real picture of that second.  python src/ram/look.py <out.jpg> <cols> <width> comp:t0:frame ...   (from motion-library; t0 = where the clip stands in his cut)"""
import sys, os, subprocess, tempfile, shutil, numpy as np, cv2
V = os.path.abspath('..'); sys.path.insert(0, V + '/tools/recipes/ramadanComputer/montage'); out, cols, w = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); A = [a.split(':') for a in sys.argv[4:]]
d = tempfile.mkdtemp(dir='G:/Temp/ram/tmp'); subprocess.run(['node', 'src/ram/render.mjs', 'png', d] + [f'{c}:{f}' for c, _, f in A], check=True, stdout=subprocess.DEVNULL)
os.chdir(V); from still import one; from concurrent.futures import ThreadPoolExecutor as TP
with TP(4) as e: B = list(e.map(lambda a: one(float(a[1]) + int(a[2]) / 30) if float(a[1]) > 0 else None, A))
room = cv2.GaussianBlur(cv2.imread('motion-library/public_ram/cut/room_empty.jpg'), (0, 0), 3).astype(np.int16); h = w * 9 // 16; S = np.zeros((h * -(-len(A) // cols), w * cols, 3), np.uint8)
for i, (a, b) in enumerate(zip(A, B)):
    p = cv2.imread(f'{d}/{a[0]}_{a[2]}.png', -1); al = p[:, :, 3:] / 255. if p.shape[2] == 4 else np.ones(p.shape[:2] + (1,)); note = ''
    if b: 
        im = cv2.imread(b); body = np.abs(cv2.GaussianBlur(im, (0, 0), 3).astype(np.int16) - room).max(2) > 38; body = cv2.morphologyEx(body.astype(np.uint8), cv2.MORPH_OPEN, np.ones((25, 25))); hit = int((body * (al[:, :, 0] > .35)).sum()); note = f'touch {hit}' if al.mean() < .9 else ''; im = (im * (1 - al) + p[:, :, :3] * al)
    else: im = p[:, :, :3] * al
    im = cv2.resize(im.astype(np.uint8), (w, h), interpolation=cv2.INTER_AREA); cv2.putText(im, f'{a[0]} {a[2]} {note}', (6, 20), 0, .5, (0, 255, 255), 1, cv2.LINE_AA); S[i // cols * h:i // cols * h + h, i % cols * w:i % cols * w + w] = im
cv2.imwrite(out, S, [1, 90]); shutil.rmtree(d); print(out)
