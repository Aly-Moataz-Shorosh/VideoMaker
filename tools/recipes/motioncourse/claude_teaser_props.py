"""Props for the 'claude-opinion' teaser (Claude's opinion of Aly's motion course, 2026-12-04).
env = mouth opening per frame (30 fps) from the ElevenLabs voice (RMS -> dB -> 0..1)."""
import json, subprocess, sys
import numpy as np
P = sys.argv[1]  # project folder
voice = P + '/assets/ai/elevenlabs/claude_opinion_v1.mp3'
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', voice, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout
a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
hop = 16000 / 30
e = np.array([np.sqrt(np.mean(a[int(i * hop):int((i + 1) * hop)] ** 2) + 1e-9) for i in range(int(len(a) / hop))])
e = np.clip((20 * np.log10(e) + 45) / 30, 0, 1)
e = np.convolve(e, [0.25, 0.5, 0.25], 'same')
props = {'duration': 92, 'env': [round(float(x), 2) for x in e]}
json.dump(props, open(P + '/work/claude_teaser/props.json', 'w'))
print('frames', len(e))
