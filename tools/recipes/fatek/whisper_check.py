"""Whisper hear-check of voice files: python whisper_check.py <wav> ... -> text + word times (prompted to keep English words in Latin)."""
import subprocess, sys, json, numpy as np
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
from faster_whisper import WhisperModel
m = WhisperModel(str(Path.home() / 'ai-models' / 'faster-whisper-large-v3-turbo'), device='cpu', compute_type='int8', cpu_threads=10)
out = {}
for f in sys.argv[1:]:
    b = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout
    a = np.concatenate([np.zeros(8000, np.float32), np.frombuffer(b, np.float32), np.zeros(8000, np.float32)])
    seg, _ = m.transcribe(a, language='ar', word_timestamps=True, beam_size=5,
                          initial_prompt='عامية مصرية. الأرقام بالحروف. الكلمات الإنجليزي بالحروف الإنجليزي مثل thumbnail و MrBeast.')
    seg = list(seg)
    out[Path(f).stem] = [dict(w=w.word, s=round(w.start - .5, 2), e=round(w.end - .5, 2)) for s in seg for w in s.words]
    print('##', Path(f).stem, '|', ' '.join(s.text.strip() for s in seg), flush=True)
json.dump(out, open(sys.argv[1].rsplit('/', 1)[0] + '/words_check.json', 'w', encoding='utf-8'), ensure_ascii=False)
