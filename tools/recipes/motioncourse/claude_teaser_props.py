"""Props for the 'claude-opinion' teaser (Claude's opinion of Aly's motion course).
v2 (Aly review 2026-12-04): voice = v1 take with 3 lines swapped for the v2 take (length / 56 topics + tools / برشّحلك + topic videos).
PIECES = (file, src start, src end); cuts sit in silences (silencedetect -40 dB). WARP maps new time -> the time the boards were
written in (v1 voice time; 200+ = new stats board, 300+ = topic-videos board). env = mouth opening per frame (30 fps)."""
import json, subprocess, sys
import numpy as np
P = sys.argv[1]  # project folder
A = P + '/assets/ai/elevenlabs/'
V1, V2, V3 = A + 'claude_opinion_v1.mp3', A + 'claude_opinion_v2_lines.mp3', A + 'claude_opinion_v3_stats.mp3'  # v3: stats line without Mocha/DUIK
V4 = A + 'claude_opinion_v4_montage.mp3'  # «ودي الستة وخمسين موضوع، متقسمين على خمسة وعشرين فيديو» + the 56-topic montage (music only)
PER, MSTART = 1.45, 4.6  # seconds per topic; montage items start 4.6 s after the line starts
MGAP = MSTART + PER * 56 + 0.9 - 4.32
PIECES = [(V1, 0.0, 16.1, 0.1), (V2, 0.0, 6.25, 0.15), (V1, 23.8, 37.3, 0.25), (V3, 0.0, 7.30, 0.25), (V4, 0.0, 4.32, MGAP), (V1, 37.55, 83.15, 0.1), (V2, 13.05, 18.85, 0.0)]
TAIL = 5.7
def load(f):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', '48000', '-f', 's16le', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768
SR = 48000; src = {V1: load(V1), V2: load(V2), V3: load(V3), V4: load(V4)}
out, starts = [], []
for f, a, b, gap in PIECES:
    x = src[f][int(a * SR):int(b * SR)].copy(); n = int(0.01 * SR)
    x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n)  # 10 ms fades at every cut
    starts.append(sum(len(o) for o in out) / SR); out += [x, np.zeros(int(gap * SR), np.float32)]
voice = np.concatenate(out + [np.zeros(int(TAIL * SR), np.float32)])
dur = round(len(voice) / SR, 2)
pub = 'motion-library/public/projects/claudeop/voice_v3.wav'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', pub], input=voice.astype(np.float32).tobytes())
s = starts  # new start of each piece
end_voice = s[6] + (18.85 - 13.05)
WARP = [  # [new0, new1, old0, old1]
    [0, 16.1, 0, 16.1], [16.1, s[1] + 0.68, 16.2, 17.24], [s[1] + 0.68, s[1] + 4.34, 17.24, 21.76], [s[1] + 4.34, s[2], 21.76, 23.8],
    [s[2], s[2] + 13.5, 23.8, 37.3], [s[2] + 13.5, s[4], 200, 200 + (s[4] - s[2] - 13.5)], [s[4], s[5], 400, 400 + (s[5] - s[4])],
    [s[5], s[5] + 45.6, 37.55, 83.15], [s[5] + 45.6, s[6] + 1.6, 83.15, 84.6], [s[6] + 1.6, end_voice, 300, 300 + (end_voice - s[6] - 1.6)],
    [end_voice, dur, 86.4, 86.4 + dur - end_voice]]
hop = SR / 30
e = np.array([np.sqrt(np.mean(voice[int(i * hop):int((i + 1) * hop)] ** 2) + 1e-9) for i in range(int(len(voice) / hop))])
e = np.clip((20 * np.log10(e) + 45) / 30, 0, 1); e = np.convolve(e, [0.25, 0.5, 0.25], 'same')
# virtual beats of the new boards = 200 + (new time - start of the stats board) etc.
v2w = lambda w, piece, base, b0: base + (s[piece] + (w - PIECES[piece][1])) - b0
props = {'duration': dur, 'voice': 'projects/claudeop/voice_v3.wav', 'warp': [[round(v, 3) for v in r] for r in WARP], 'env': [round(float(x), 2) for x in e],
         'stats': {k: round(v2w(w, 3, 200, s[2] + 13.5), 2) for k, w in {'n56': 0.38, 'f16': 2.06, 'ae': 4.52, 'ps': 5.58, 'ai': 6.48}.items()},
         'topics': {k: round(v2w(w, 6, 300, s[6] + 1.6), 2) for k, w in {'kol': 14.94, 'video': 16.32, 'watch': 17.10, 'need': 18.12}.items()}}
AREA = {'anim': 'الحركة والجراف', 'assets': 'تجهيز فوتوشوب واليستريتور', 'text': 'الكتابة', 'shapes': 'Shape Layers', 'character': 'الشخصيات والـ Lip Sync',
        'concepts': 'المصطلحات والتصميم', 'ui': 'واجهة البرنامج', 'vfx': 'كروما وروتو وتراكينج', 'breakdown': 'تفكيك شغل حقيقي', '3d': 'الـ 3D', 'practice': 'تاسكات ومراجعة',
        'finish': 'التشطيب والبلاجنز', 'masks': 'Masks + Mattes', 'export': 'الرندر والتصدير', 'effects': 'الإفكتات الجاهزة', 'audio': 'الصوت والسرعة'}
D = json.load(open(P + '/work/claude_teaser/stats.json', encoding='utf-8'))
items = sorted(((v, k) for k, v in D['area'].items()), reverse=True)
def squarify(items, x, y, w, h):  # classic squarified treemap
    out = []; items = list(items)
    while items:
        tot = sum(v for v, _ in items); short = min(w, h); row = []; best = 1e9
        for it in items:
            r = row + [it]; s_ = sum(v for v, _ in r) / tot * w * h; side = s_ / short
            worst = max(max(side / (v / tot * w * h / side), (v / tot * w * h / side) / side) for v, _ in r)
            if worst > best: break
            best = worst; row = r
        s_ = sum(v for v, _ in row) / tot * w * h; side = s_ / short; off = 0
        for v, k in row:
            L = v / tot * w * h / side
            out.append([x + off, y, side, L, k, v] if w < h else [x, y + off, side, L, k, v]) if False else None
            if w >= h: out.append([x, y + off, side, L, k, v])
            else: out.append([x + off, y, L, side, k, v])
            off += L
        if w >= h: x += side; w -= side
        else: y += side; h -= side
        items = items[len(row):]
    return out
import re
FIX = {26: 'الكتابة على مسار + Source Text'}  # 4:59 = text on a path (transcript), not guides
LBL = lambda r, l: re.sub(r'(?<=[A-Za-z0-9])\s+و\s+(?=[A-Za-z0-9])', ' + ', FIX.get(r, l))  # «و» between English words renders like "g"
SPL = json.load(open(P + '/work/claude_teaser/topic_split.json', encoding='utf-8'))
T56 = json.load(open(P + '/work/claude_teaser/topics56.json', encoding='utf-8'))
props['mont'] = {'t0': 400, 'start': 400 + MSTART, 'per': PER, 'w56': 400 + 0.28, 'w25': 400 + 2.84,
                 'items': [[LBL(x['row'], x['label']), x['video']] for x in T56], 'vids': [[v['n'], v['title']] for v in SPL]}
props['loud'] = [round(s[4] + 4.4, 2), round(s[5] - 0.3, 2)]
# v3b (Aly: «voice بيتكلم عليهم» + «مكتبة لتوليد الاصوات مجانية» = free alternative to ElevenLabs): edge-tts says each topic's
# English name (topic_voice.py), on its OWN track (the Claude mouth follows only his voice). Clip k starts 0.2 s after topic k pops in.
import os
CW = P + '/assets/tts_topics/topics.json'
if os.path.exists(CW):
    words = np.zeros(len(voice), np.float32); TV = json.load(open(CW, encoding='utf-8'))
    for m in TV['items']:
        x = load(P + '/assets/tts_topics/' + m['local']).copy()
        x *= 0.1 / (np.sqrt(np.mean(x[np.abs(x) > 0.01] ** 2)) + 1e-9)  # same speech level for every clip
        n = int(0.03 * SR); x[-n:] *= np.linspace(1, 0, n)
        a0 = int((s[4] + MSTART + PER * (m['row'] - 1) + 0.2) * SR); words[a0:a0 + len(x)] += x[:len(words) - a0]
    words = np.clip(words, -0.98, 0.98)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', 'motion-library/public/projects/claudeop/words_v3.wav'], input=words.tobytes())
    props['words'] = 'projects/claudeop/words_v3.wav'
    print('topic voice', TV['voice'], len(TV['items']))
props['vlist'] = [[v['title'], v['min']] for v in SPL]
props['fields'] = [[round(a, 1), round(b, 1), round(c, 1), round(d, 1), k, AREA[k], round(v)] for a, b, c, d, k, v in squarify(items, 0, 0, 1090, 300)]
json.dump(props, open(P + '/work/claude_teaser/props_v3b.json', 'w'))
print('dur', dur, 'starts', [round(x, 2) for x in s], props['stats'], props['topics'], 'loud', props['loud'])
