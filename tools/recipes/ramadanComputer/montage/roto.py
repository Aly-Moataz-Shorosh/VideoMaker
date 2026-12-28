"""Real roto of him for a whole planned clip, 30 fps, in the series colour: python roto.py <clip id> [...]  -> motion-library/public_ram/cut/<id>/me_NNNN.webp (him alone, hair and fingers, no soft halo).  One pass: Premiere-like frame -> RVM -> rim colour cleaned -> pieces of the room taken off (clean_cut)."""
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); from ep import EP
import sys, os, json, subprocess, numpy as np, cv2; H_ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H_, 'tools']
from shot import shot; from plan import C; import onnxruntime as ort; from concurrent.futures import ThreadPoolExecutor as TP
E = 'projects/2026-12-07 youtube ramadanComputer/input/' + EP + '/'; TL = json.load(open(E + 'montage_work/ex/tl.json')); M = E + 'montage_media/'; P = {c[0]: c for c in C}
exec(open(H_ + '/cut_out.py', encoding='utf8').read().split('def no_rim')[1].join(['def no_rim', '']).split('def save')[0])
def run(n, t0=None, dur=None, x0=230, x1=1690):
    c = P.get(n); t0 = c[1] if t0 is None else t0; N = round((c[2] if dur is None else dur) * 30); raw = f'G:/Temp/ram/roto/{n}'; out = f'motion-library/public_ram/cut/{n}'; os.makedirs(raw, exist_ok=True); os.makedirs(out, exist_ok=True)
    so = ort.SessionOptions(); so.intra_op_num_threads = 8; s = ort.InferenceSession('tools/models/rvm_mobilenetv3_fp32.onnx', so, providers=['CPUExecutionProvider']); mem = [np.zeros([1, 1, 1, 1], np.float32)] * 4; F = []
    def save(k, b, ph):
        A = np.zeros((1080, 1920), np.float32); A[:, x0:x1] = ph; A = np.clip((cv2.erode(A, np.ones((3, 3))) - .12) / .8, 0, 1); cv2.imwrite(f'{raw}/bg_{k:04d}.jpg', b, [1, 90]); cv2.imwrite(f'{raw}/me_{k:04d}.webp', np.dstack([no_rim(b, A), (A * 255).astype(np.uint8)]), [cv2.IMWRITE_WEBP_QUALITY, 92])
    with TP(5) as ex:
        for k, b in enumerate(shot(TL, E + '20261226_180219.mp4', M + 'colour_series.cube', M + 'depth.png', float(t0), N)):
            im = cv2.cvtColor(b[:, x0:x1], cv2.COLOR_BGR2RGB).astype(np.float32) / 255; _, ph, *mem = s.run(None, {'src': im.transpose(2, 0, 1)[None], **{f'r{i + 1}i': mem[i] for i in range(4)}, 'downsample_ratio': np.array([.4], np.float32)}); F.append(ex.submit(save, k, b.copy(), ph[0, 0].copy()))
            while len(F) > 12: F.pop(0).result()
    [f.result() for f in F]; print(n, N, subprocess.run([sys.executable, H_ + '/clean_cut.py', raw, 'motion-library/public_ram/cut/room_empty.jpg', out], capture_output=True, text=True).stdout.strip(), flush=True); import shutil; shutil.rmtree(raw)
if __name__ == '__main__':
    for n in sys.argv[1:]: q = n.split(':'); run(q[0], *(map(float, q[1:3]) if len(q) > 1 else ()))
