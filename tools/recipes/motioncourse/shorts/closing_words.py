"""Words of the closing video (short 56): faster-whisper on its audio -> work/shorts/closing_words.json + sentence list."""
import json, subprocess, sys, pathlib
import numpy as np
from faster_whisper import WhisperModel
P = pathlib.Path(r'E:/root/output/_claude/Aly Shorosh - Content Creator/automations/video-maker/projects/2026-10-20 youtube motionGraphics course')
src = P / 'output/episodes/2026-12-05 16-09-15.mp4'
out = P / 'work/shorts/closing_words.json'
if not out.exists():
    aud = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', str(src), '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout, np.int16).astype(np.float32) / 32768
    m = WhisperModel('large-v3-turbo', device='cpu', compute_type='int8')
    segs, _ = m.transcribe(aud, language='ar', word_timestamps=True, beam_size=5, initial_prompt='ختام كورس الموشن جرافيك After Effects باللهجة المصرية.')
    W = [dict(w=w.word.strip(), start=round(w.start, 2), end=round(w.end, 2)) for s in segs for w in s.words if w.word.strip()]
    json.dump(W, open(out, 'w', encoding='utf-8'), ensure_ascii=False)
W = json.load(open(out, encoding='utf-8'))
cur = []
for w in W:
    if cur and w['start'] - cur[-1]['end'] >= 0.55:
        print(f"[{cur[0]['start']:.2f}-{cur[-1]['end']:.2f}] " + ' '.join(x['w'] for x in cur)); cur = []
    cur.append(w)
if cur: print(f"[{cur[0]['start']:.2f}-{cur[-1]['end']:.2f}] " + ' '.join(x['w'] for x in cur))
