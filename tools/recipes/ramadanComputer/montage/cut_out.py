"""His shot as pictures for a scene that moves him inside a photo (VOX example): bg_NNNN.jpg = the whole graded frame, me_NNNN.webp = him alone (body mask), 30 fps.
python cut_out.py <S> <phone original .mp4> <first second> <frames> <mask .npz, 60 fps> <out folder>"""
import sys, json, os, numpy as np, cv2; sys.path.insert(0, 'tools'); from body_on_timeline import masks; from shot import shot
S, rec, a, n, z, out = sys.argv[1:7]; m, x0 = masks(z); os.makedirs(out, exist_ok=True); from concurrent.futures import ThreadPoolExecutor as TP
def no_rim(b, A):      # wall light left on his outline: a rim pixel clearly lighter than him just inside takes his own colour
    inn = (cv2.erode(A, np.ones((11, 11))) > .95).astype(np.float32); w = cv2.GaussianBlur(inn, (0, 0), 7); f = b.astype(np.float32)
    own = cv2.GaussianBlur(f * inn[..., None], (0, 0), 7) / np.maximum(w, 1e-3)[..., None]; lum = lambda q: q @ np.float32([.114, .587, .299])
    k = np.clip((lum(f) - lum(own) - 14) / 22, 0, 1) * (A > 0) * (inn < .5) * (w > .02); k = cv2.GaussianBlur(k.astype(np.float32), (0, 0), .8)[..., None]
    return np.clip(f * (1 - k) + own * k, 0, 255).astype(np.uint8)
def save(k, b):
    A = np.zeros((1080, 1920), np.float32); A[:, x0:x0 + m.shape[2]] = m[min(k * 2, len(m) - 1)] / 255.; A = np.clip((cv2.erode(A, np.ones((3, 3))) - .12) / .8, 0, 1)
    cv2.imwrite(f'{out}/bg_{k:04d}.jpg', b, [1, 94]); cv2.imwrite(f'{out}/me_{k:04d}.webp', np.dstack([no_rim(b, A), (A * 255).astype(np.uint8)]), [cv2.IMWRITE_WEBP_QUALITY, 93])
with TP(6) as ex: r = [ex.submit(save, k, b) for k, b in enumerate(shot(json.load(open(S + '/ex/tl.json')), rec, S + '/luts/series.cube', S + '/luts/depth.png', float(a), int(n)))]
[x.result() for x in r]; print(len(r), 'frames')
