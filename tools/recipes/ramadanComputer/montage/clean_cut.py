"""Remove pieces of the room that the body mask took with a fast hand: a bright pixel (wall, frame, screen) that equals the empty room is not him.   python clean_cut.py <cut folder with bg_/me_> <room_empty.jpg> <out folder>"""
import sys, os, glob, cv2, numpy as np; from concurrent.futures import ThreadPoolExecutor as TP
D, room, O = sys.argv[1:4]; os.makedirs(O, exist_ok=True); E = cv2.GaussianBlur(cv2.imread(room), (0, 0), 1.6).astype(np.int16); el = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (r, r))
def one(f):
    m = cv2.imread(f, -1); b = cv2.GaussianBlur(cv2.imread(f.replace('me_', 'bg_').replace('.webp', '.jpg')), (0, 0), 1.6).astype(np.int16); a = m[:, :, 3]
    d = np.abs(b - E).max(2); room_px = ((d < 20) & (b.max(2) > 62) & (a > 0)).astype(np.uint8); room_px = cv2.morphologyEx(room_px, cv2.MORPH_CLOSE, el(9)); y0 = int(np.argmax((a > 128).sum(1) > 12)); hx = int(np.median(np.nonzero(a[y0:y0 + 70] > 128)[1])); room_px[y0:y0 + 300, hx - 130:hx + 130] = 0      # never touch his head
    out = ((a <= 40) | (room_px > 0)).astype(np.uint8); n, lab = cv2.connectedComponents(out); edge = np.unique(np.concatenate([lab[0], lab[:, 0], lab[:, -1]])); room_px &= np.isin(lab, edge[edge > 0]).astype(np.uint8)      # only what opens to the outside
    keep = cv2.morphologyEx(((a > 40) & (room_px == 0)).astype(np.uint8), cv2.MORPH_OPEN, el(7))
    n, lab, st, _ = cv2.connectedComponentsWithStats(keep); big = np.isin(lab, [i for i in range(1, n) if st[i, 4] > 2500]).astype(np.uint8); soft = cv2.GaussianBlur(cv2.dilate(big, el(5)).astype(np.float32), (0, 0), 1.2)
    k = np.clip(soft, 0, 1); k[y0:y0 + 300, hx - 130:hx + 130] = 1; cut = int((a > 128).sum() - ((a * k) > 128).sum()); m[:, :, 3] = (a * k).astype(np.uint8); cv2.imwrite(os.path.join(O, os.path.basename(f)), m, [cv2.IMWRITE_WEBP_QUALITY, 93]); return cut
with TP(6) as ex: r = list(ex.map(one, sorted(glob.glob(D + '/me_*.webp'))))
print(len(r), 'frames, pixels removed: median', int(np.median(r)), 'max', max(r), 'at', int(np.argmax(r)))
