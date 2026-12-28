"""One still photo of a person -> cut out and printed in the two inks of the intro.  python print_photo.py <photo> <out name in public_ram/ppl> [gamma] [keep = part of the height to keep, from the top of the head] """
import cv2, sys, numpy as np, onnxruntime as ort
f, n = sys.argv[1:3]; gam = float(sys.argv[3]) if len(sys.argv) > 3 else 1.; keep = float(sys.argv[4]) if len(sys.argv) > 4 else 1.
im = cv2.imread(f, -1)
if im.ndim == 3 and im.shape[2] == 4: p = im[:, :, 3].astype(np.float32) / 255; im = im[:, :, :3]
else:
    im = im[:, :, :3]; s = ort.InferenceSession('tools/models/rvm_mobilenetv3_fp32.onnx', providers=['CPUExecutionProvider']); mem = [np.zeros([1, 1, 1, 1], np.float32)] * 4
    for _ in range(4): _, p, *mem = s.run(None, {'src': cv2.cvtColor(im, cv2.COLOR_BGR2RGB).astype(np.float32).transpose(2, 0, 1)[None] / 255, **{f'r{j + 1}i': mem[j] for j in range(4)}, 'downsample_ratio': np.array([.45], np.float32)})
    p = p[0, 0]
ys, xs = np.where(p > .5); top, bot = ys.min(), ys.min() + (ys.max() - ys.min()) * keep; H, W = 1000, 1200; z = 962 / (bot - top); hx = np.where(p[top:top + int((bot - top) * .3)] > .5)[1]; cx = (hx.min() + hx.max()) / 2; M = np.float32([[z, 0, W / 2 - cx * z], [0, z, 38 - top * z]])
g = cv2.warpAffine(cv2.createCLAHE(1.7, (6, 6)).apply(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)), M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32); al = cv2.warpAffine(p, M, (W, H)); lo, hi = np.percentile(g[al > .6], (4, 96)); g = np.clip((g - lo) / (hi - lo), 0, 1) ** gam; g = np.clip(g + .55 * (g - cv2.GaussianBlur(g, (0, 0), 6)), 0, 1)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); d = np.cos((xx + yy) * .7071 * np.pi / 5.4) * np.cos((xx - yy) * .7071 * np.pi / 5.4) * .5; k = np.clip((g + d * .55 - .47) * 9 + .5, 0, 1)[..., None]; B, I = np.array([150, 181, 210], np.float32), np.array([11, 12, 20], np.float32); c = I * (1 - k) + B * k
al = np.clip((cv2.GaussianBlur(al, (0, 0), 1.5) - .45) * 6, 0, 1); e = cv2.GaussianBlur(cv2.dilate(al, cv2.getStructuringElement(2, (17, 17))), (0, 0), 1.2); c = c * al[..., None] + B * 1.08 * (1 - al[..., None]); cv2.imwrite(f'motion-library/public_ram/ppl/{n}.png', np.dstack([np.clip(c, 0, 255).astype(np.uint8), (e * 255).astype(np.uint8)])); print(n, 'edges of him', round((xs.min() - cx) * z + 600), round((xs.max() - cx) * z + 600))
