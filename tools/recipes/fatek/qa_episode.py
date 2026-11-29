"""QA gate for a «فاتك إيه؟» episode render: black frames, frozen picture, loudness, voice sync.
Usage: python qa_episode.py <episode.mp4> <props.json> <voice.wav>"""
import json, re, subprocess, sys
import numpy as np
sys.stdout.reconfigure(encoding='utf-8')
mp4, props, voice = sys.argv[1:4]
P = json.load(open(props, encoding='utf-8'))
def ff(args): return subprocess.run(['ffmpeg', '-hide_banner', '-nostats', *args], capture_output=True, text=True, errors='ignore').stderr
err = ff(['-i', mp4, '-vf', 'blackdetect=d=0.3:pix_th=0.06,freezedetect=n=0.002:d=2', '-an', '-f', 'null', '-'])
blacks = re.findall(r'black_start:([\d.]+) black_end:([\d.]+)', err)
freezes = re.findall(r'freeze_start: ([\d.]+)', err)
print('black >0.3 s:', blacks or 'none'); print('freeze >2 s:', freezes or 'none')
loud = ff(['-i', mp4, '-af', 'ebur128=peak=true', '-vn', '-f', 'null', '-'])
I = re.findall(r'I:\s+(-?[\d.]+) LUFS', loud); TP = re.findall(r'Peak:\s+(-?[\d.]+) dBFS', loud)
print('integrated', I[-1] if I else '?', 'LUFS, true peak', TP[-1] if TP else '?', 'dBFS')
def load(f, ss, t):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(ss), '-t', str(t), '-i', f, '-ac', '1', '-ar', '8000', '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(b, np.float32)
worst = 0
for s in P['segs']:
    if s['kind'] not in ('studio', 'item', 'hook'): continue
    t_ep = s['from_'] / 30 + 1.0; t_v = s.get('vFrom', 0) / 30 + 1.0
    a = load(mp4, t_ep, 4); b = load(voice, t_v - 0.1, 4.2)
    if len(a) < 8000 or len(b) < 8000: continue
    a = a - a.mean(); c = np.correlate(b - b.mean(), a, 'valid'); lag = (np.argmax(c) - 800) / 8   # ms
    worst = max(worst, abs(lag))
    if abs(lag) > 5: print(f"sync {s['kind']} {s.get('n', '')} at {t_ep:.1f}s: {lag:.1f} ms")
print('voice sync worst', round(worst, 1), 'ms')
