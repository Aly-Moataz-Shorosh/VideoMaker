"""Colour of the Ramadan series (Aly 2026-12-27: «depth without spoiling anything… a simple change of saturation, exposure and some colours that improves the original picture… my features with their details as they are»).
One .cube for one adjustment layer, no mask, no cut-out: LIGHT = the picture as Premiere shows it, only exposure and deeper blacks (slope >= 1 on skin, so the modelling of his face stays);
COLOUR = part of the way back to the phone's true colours (it filmed HLG / BT.2020, Premiere 2020 shows it washed out). Never take the light from the converted picture: its highlight curve flattened his forehead to 37-59 % of its detail.
Depth = depth.png above it (soft shade in the corners).      python natural.py <out dir>  -> natural.cube, deeper.cube, depth.png"""
import sys, subprocess, numpy as np, cv2
from scipy.interpolate import PchipInterpolator as Cur
ss = lambda x, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
VF = "setparams=range=pc:color_primaries=bt2020:color_trc=arib-std-b67:colorspace=bt2020nc,zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:param=0.4:desat=0,zscale=t=bt709:m=bt709:r=pc,format=rgb48le"
def true709(x):      # x = RGB as Premiere shows it (file matrix read as 709), any shape (..., 3) -> true Rec.709
    s = x.shape; q = x.reshape(-1, 3).astype(np.float64); y = q @ [.2126, .7152, .0722]; cb, cr = (q[:, 2] - y) / 1.8556, (q[:, 0] - y) / 1.5748
    p = np.stack([y, cb + .5, cr + .5], 1).clip(0, 1); n = len(p); w = 512; h = -(-n // w); p = np.vstack([p, np.full((w * h - n, 3), .5)])      # Y Cb Cr are the file's own numbers
    o = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'yuv444p16le', '-s', f'{w}x{h}', '-i', '-', '-vf', VF, '-f', 'rawvideo', '-'], input=(p.T * 65535).round().astype('<u2').tobytes(), stdout=subprocess.PIPE, check=True).stdout
    return (np.frombuffer(o, '<u2').reshape(-1, 3)[:n] / 65535.).reshape(s).astype(np.float32)
P = dict(natural=dict(L=[0, 6, 16, 30, 48, 66, 80, 90, 100], M=[0, 3, 11.5, 25, 43.5, 62.5, 77.5, 88, 98.5], up=0, col=.60, skin=(.30, .42), wall=(0, -.6)),
         deeper=dict(L=[0, 6, 16, 30, 48, 66, 80, 90, 100], M=[0, 2, 9, 21, 38, 56.5, 71, 81.5, 92.5], up=2.0, col=.62, skin=(.30, .42), wall=(.3, -1.5)))
to = lambda q: cv2.cvtColor(q.reshape(-1, 1, 3).astype(np.float32), cv2.COLOR_RGB2LAB).reshape(-1, 3).astype(float)
def grade(x, k):      # x = the picture as Premiere shows it; every step is smooth over all colours: no border where the wall can break into patches
    o, t = to(x), to(true709(x)); C = np.hypot(t[:, 1], t[:, 2]); skin = ss(t[:, 1], 3, 17) * ss(t[:, 2], 2, 14) * (1 - ss(C, 44, 66)) * ss(o[:, 0], 18, 42); m = ss(o[:, 0], 6, 45) * (1 - skin)
    L = Cur(k['L'], k['M'])(o[:, 0]) + k['up'] * skin; wa, wb = (k['col'] * (1 - skin) + s * skin for s in k['skin'])      # w = how far the colour goes back to the true one; least on skin
    a, b = o[:, 1] * (1 - wa) + t[:, 1] * wa + k['wall'][0] * m, o[:, 2] * (1 - wb) + t[:, 2] * wb + k['wall'][1] * m
    return cv2.cvtColor(np.stack([L, a, b], 1).astype(np.float32).reshape(-1, 1, 3), cv2.COLOR_LAB2RGB).reshape(x.shape).clip(0, 1)
def depth(w=1920, h=1080, k=.50, cx=.475, cy=.36, rx=.34, ry=.62): y, x = np.mgrid[0:h, 0:w]; r = np.hypot((x / w - cx) / rx, (y / h - cy) / ry); return k * ss(r, .60, 2.0)
def cube(f, path, n=33):
    g = np.linspace(0, 1, n); B, G, R = np.meshgrid(g, g, g, indexing='ij'); t = f(np.stack([R, G, B], -1).reshape(-1, 3))
    with open(path, 'w', newline='\n') as h: h.write('LUT_3D_SIZE %d\n' % n); h.writelines('%.6f %.6f %.6f\n' % tuple(q) for q in t)
if __name__ == '__main__':
    O = sys.argv[1]
    for n, k in P.items(): cube(lambda x: grade(x, k), f'{O}/{n}.cube')
    d = np.zeros((1080, 1920, 4), np.uint8); d[..., 3] = (depth() * 255 + np.random.default_rng(1).uniform(-.5, .5, (1080, 1920))).round().clip(0, 255); cv2.imwrite(O + '/depth.png', d)
