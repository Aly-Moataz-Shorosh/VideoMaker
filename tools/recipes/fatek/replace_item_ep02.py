"""Replace ONE item of a rendered «فاتك إيه؟» episode with a re-rendered (longer/shorter) version, WITHOUT a full re-render
(ep02 review note 7, Aly 2026-12-05: a new spoken line added inside the Nosohy item).
How: the item's voice piece got the new line (S06.wav), join_voice + presenter.mp4 got the same seconds spliced in (25 fps presenter:
splice on a time that is whole frames at 25 AND 30 fps, i.e. multiples of 0.2 s), make_props rebuilt -> render ONLY the new item
frames WITH sound, match its loudness to the leveled old episode on the part that did not change, and put it in place of the old item.
Usage (from motion-library): python ../tools/recipes/fatek/replace_item_ep02.py <new props> <old.mp4> <out.mp4> <new a> <new b> <old a> <old b> <same frames>
  new a..b = item frames in the new props; old a..b = the same item in old.mp4 (after earlier cuts); same = frames from the item start
  that are identical in both (used to match the loudness)."""
import os, shutil, subprocess, sys
import numpy as np
sys.stdout.reconfigure(encoding='utf-8')
props, old, out = sys.argv[1:4]
na, nb, oa, ob, same = map(int, sys.argv[4:9])
FPS, SR = 30, 48000
work = 'D:/Temp/fatek_patch'; os.makedirs(work, exist_ok=True)
B, T = 'D:/Temp/bundle_fatek', 'D:/Temp/fatek_tmp'
shutil.rmtree(B, ignore_errors=True); os.makedirs(T, exist_ok=True)
p2 = os.path.join(work, '_props.json'); shutil.copy(props, p2)                 # ASCII path: npx runs through cmd.exe
env = dict(os.environ, TEMP=T.replace('/', '\\'), TMP=T.replace('/', '\\'))
subprocess.run('npx remotion bundle --out-dir ' + B, shell=True, check=True, env=env, stdout=subprocess.DEVNULL)
patch = os.path.join(work, '_item.mp4')
subprocess.run(f'npx remotion render {B} fatek-episode "{patch}" --props="{p2}" --frames={na}-{nb - 1} --concurrency=6 --crf=12',
               shell=True, check=True, env=env)

def pcm(f, a, d):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(a), '-t', str(d), '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                       capture_output=True).stdout
    return np.frombuffer(b, np.float32)
x = pcm(patch, 0, same / FPS); y = pcm(old, oa / FPS, same / FPS)
gain = float(np.sqrt(np.mean(y ** 2)) / max(1e-9, np.sqrt(np.mean(x ** 2))))
print('loudness match on', same, 'frames: gain', round(20 * np.log10(gain), 2), 'dB')

fc = [f'[0:v]trim=end_frame={oa},setpts=PTS-STARTPTS[v0]', '[1:v]setpts=PTS-STARTPTS[v1]',
      f'[0:v]trim=start_frame={ob},setpts=PTS-STARTPTS[v2]', '[v0][v1][v2]concat=n=3:v=1:a=0[v]',
      f'[0:a]atrim=0:{oa / FPS},asetpts=PTS-STARTPTS,afade=t=out:st={oa / FPS - 0.01:.4f}:d=0.01[a0]',
      f'[1:a]aresample=192000,volume={gain:.5f},alimiter=limit=0.85:level=disabled:attack=1:release=50,aresample={SR},atrim=0:{(nb - na) / FPS},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,'
      f'afade=t=out:st={(nb - na) / FPS - 0.01:.4f}:d=0.01[a1]',
      f'[0:a]atrim={ob / FPS},asetpts=PTS-STARTPTS,afade=t=in:d=0.01[a2]', '[a0][a1][a2]concat=n=3:v=0:a=1[a]']
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', old, '-i', patch, '-filter_complex', ';'.join(fc), '-map', '[v]', '-map', '[a]',
                '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-c:a', 'aac', '-b:a', '256k',
                '-ar', str(SR), '-movflags', '+faststart', out], check=True)
print('done', out)
for d in (work, B, T): shutil.rmtree(d, ignore_errors=True)
