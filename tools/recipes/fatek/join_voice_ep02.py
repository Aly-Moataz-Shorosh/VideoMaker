"""ep02: join the HeyGen TTS pieces (assets/voice/S00..S17 + S99) -> assets/voice/ep02_voice_all.wav + ep02_voice_parts.json.
Edges trimmed (60 ms before the first sound, 120 ms after the last), 10 ms fades, 0.25 s silence between pieces.
The hook (S00) ends exactly at its trimmed end, so the next piece never leaks into the hook (ep01 hook->intro problem)."""
import json, os, subprocess, sys, wave
import numpy as np
EP = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); V = os.path.join(EP, 'assets', 'voice')
KEYS = ['S00'] + [f'S{i:02d}' for i in range(1, 18)] + ['S99']
SR, GAP = 48000, 0.25
def load(f):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(b, np.float32)
out, parts, t = [], [], 0.0
for k in KEYS:
    a = load(os.path.join(V, k + '.wav')); idx = np.where(np.abs(a) > 0.01)[0]
    s = max(0, idx[0] - int(0.06 * SR)); en = min(len(a), idx[-1] + int(0.12 * SR))
    a = a[s:en].copy(); fd = int(0.01 * SR); a[:fd] *= np.linspace(0, 1, fd); a[-fd:] *= np.linspace(1, 0, fd)
    parts.append(dict(key=k, t0=round(t, 3), dur=round(len(a) / SR, 3), trim_start=round(float(s) / SR, 3)))
    out += [a, np.zeros(int(GAP * SR), np.float32)]; t += len(a) / SR + GAP
y = np.clip(np.concatenate(out), -1, 1)
w = wave.open(os.path.join(V, 'ep02_voice_all.wav'), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((y * 32767).astype(np.int16).tobytes()); w.close()
json.dump(parts, open(os.path.join(V, 'ep02_voice_parts.json'), 'w'), indent=1)
print('voice', round(len(y) / SR, 2), 's', [(p['key'], p['dur']) for p in parts])
