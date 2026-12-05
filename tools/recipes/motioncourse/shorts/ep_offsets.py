"""Offset of every course episode inside the full MP3: mp3_second = episode_second + OFF[v] (audio cross-correlation, 8 kHz).
Writes <project>/work/shorts/ep_offsets.json.   python -X utf8 ep_offsets.py"""
import json, subprocess, sys, pathlib
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from episodes import STARTS
P = pathlib.Path(r'E:/root/output/_claude/Aly Shorosh - Content Creator/automations/video-maker/projects/2026-10-20 youtube motionGraphics course')
EP = pathlib.Path(r'F:/_root/output/_claude/Aly Shorosh - Content Creator/automations/video-maker/projects/2026-10-20 youtube motionGraphics course/output/الحلقات_مضغوطة/uploaded')
MP3 = P / 'input/2021-04-16 13-35-28.mp3'
SR = 8000


def pcm(f, ss, d):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(ss), '-t', str(d), '-i', str(f), '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True).stdout
    return np.frombuffer(r, np.int16).astype(np.float32)


out = {}
for v in range(1, 26):
    guess = 0.0 if v == 1 else STARTS[v] - 0.5
    probe = 120.0                                    # episode second used for the check
    a = pcm(EP / f'{v}.mp4', probe, 20)
    b = pcm(MP3, guess + probe - 10, 40)
    n = len(a) + len(b)
    c = np.fft.irfft(np.fft.rfft(b, n * 2) * np.conj(np.fft.rfft(a, n * 2)))[: len(b)]
    lag = int(np.argmax(c)) / SR                     # where the episode window starts inside b
    off = guess - 10 + lag
    out[v] = round(off, 3)
    print(v, 'guess', round(guess, 2), 'found', round(off, 3), 'diff', round(off - guess, 3))
(P / 'work/shorts').mkdir(parents=True, exist_ok=True)
json.dump(out, open(P / 'work/shorts/ep_offsets.json', 'w'), indent=1)
