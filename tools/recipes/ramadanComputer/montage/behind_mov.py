"""Cut Aly's body out of a transparent layer, so the layer sits BEHIND him in Premiere (alpha x `behind` mask, 30 fps layer, 60 fps mask).
python behind_mov.py <layer .mov with alpha> <mask .npz from body_on_timeline> <out .mov ProRes 4444>"""
import sys, subprocess, numpy as np
sys.path.insert(0, 'tools'); from body_on_timeline import masks, behind
a, z, o = sys.argv[1:4]; W, H = 1920, 1080; m, x0 = masks(z)
r = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', a, '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'], stdout=subprocess.PIPE, bufsize=W * H * 4)
w = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'prores_ks', '-profile:v', '4444', '-pix_fmt', 'yuva444p10le', '-vendor', 'apl0', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', o], stdin=subprocess.PIPE)
k = 0
while len(b := r.stdout.read(W * H * 4)) == W * H * 4:
    f = np.frombuffer(b, np.uint8).reshape(H, W, 4).copy(); al = f[:, :, 3]
    if al.any(): f[:, :, 3] = (al * behind(m, x0, min(2 * k, len(m) - 1))).astype(np.uint8)
    w.stdin.write(f.tobytes()); k += 1
w.stdin.close(); w.wait(); print(k, 'frames')
