"""ep03: ONE HeyGen TTS call (all sections, assets/voice/tts_all.wav) -> one wav per section, cut at the quietest
10 ms in the 0.5 s before each section's first word (Whisper times) -> S00.wav (hook, voice only, NOT rendered) +
ep03_voice_render.wav = S01..S09 with 0.25 s gaps (edges trimmed like ep02) + parts json. S99 = ep02's closing clip (reused).
  python split_join_voice_ep03.py <ep dir>"""
import json, os, subprocess, sys, wave
import numpy as np
EP = sys.argv[1]; V = os.path.join(EP, 'assets', 'voice'); SR, GAP = 48000, 0.25
STARTS = [('S00a', 0.0), ('S00b', 2.92), ('S01', 5.62), ('S02', 7.12), ('S03', 25.84), ('S04', 42.02), ('S05', 70.02),
          ('S06', 82.54), ('S07', 101.0), ('S08', 119.06), ('S09', 127.5)]
def load(f):
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                                        capture_output=True).stdout, np.float32)
def save(f, y):
    w = wave.open(f, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
def trim(a):
    idx = np.where(np.abs(a) > 0.01)[0]; s = max(0, idx[0] - int(.06 * SR)); e = min(len(a), idx[-1] + int(.12 * SR))
    a = a[s:e].copy(); fd = int(.01 * SR); a[:fd] *= np.linspace(0, 1, fd); a[-fd:] *= np.linspace(1, 0, fd); return a
a = load(os.path.join(V, 'tts_all.wav')); win = int(.01 * SR)
cuts = []
for k, t in STARTS:
    if t == 0: cuts.append(0); continue
    lo, hi = int((t - .5) * SR), int((t + .05) * SR)
    e = [np.abs(a[i:i + win]).mean() for i in range(lo, hi - win, win)]
    cuts.append(lo + int(np.argmin(e)) * win + win // 2)
cuts.append(len(a))
pieces = {k: trim(a[cuts[i]:cuts[i + 1]]) for i, (k, _) in enumerate(STARTS)}
for k, p in pieces.items(): save(os.path.join(V, k + '.wav'), p)
hook = np.concatenate([pieces['S00a'], np.zeros(int(.3 * SR), np.float32), pieces['S00b']]); save(os.path.join(V, 'S00.wav'), hook)
out, parts, t = [], [], 0.0
for k in ['S01', 'S02', 'S03', 'S04', 'S05', 'S06', 'S07', 'S08', 'S09']:
    p = pieces[k]; parts.append(dict(key=k, t0=round(t, 3), dur=round(len(p) / SR, 3)))
    out += [p, np.zeros(int(GAP * SR), np.float32)]; t += len(p) / SR + GAP
save(os.path.join(V, 'ep03_voice_render.wav'), np.concatenate(out))
json.dump(parts, open(os.path.join(V, 'ep03_voice_parts.json'), 'w'), indent=1)
print('render voice', round(t, 2), 's', [(p['key'], p['dur']) for p in parts], '| hook', round(len(hook) / SR, 2))
