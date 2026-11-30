"""Props for comp `fatek-episode` — ep01 review_03 (Aly's 24 notes on review_02).
1) joins the v3 voice pieces (assets/voice_v3, trimmed edges, 0.25 s gaps) -> assets/voice_v3/ep01_voice_all.wav + parts json
2) copies every picture / clip / logo into public/projects/fatek/ep01/v3
3) builds segments (hook with generated clips, studio + ad, items with shots/logos/badges, outro) + captions from the SCRIPT text.
Run once without --voice-only to write work/props_ep01_v3.json."""
import json, os, re, shutil, subprocess, sys, wave
import numpy as np
sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__)); EP = os.path.dirname(HERE)
ML = os.path.abspath(os.path.join(EP, '..', '..', '..', 'motion-library')); PUB = os.path.join(ML, 'public', 'projects', 'fatek', 'ep01', 'v3')
R = os.path.join(EP, 'research')
sys.path.insert(0, HERE)
from ep01_data_v3 import HOOK, HOOK_CLIPS, ITEMS
FPS = 30
VM = json.load(open(os.path.join(EP, 'assets/voice_v3/voice_map.json')))
JOINED = os.path.join(EP, 'assets/voice_v3/ep01_voice_all.wav'); PARTS = os.path.join(EP, 'assets/voice_v3/ep01_voice_parts.json')

def join_voice():
    SR, GAP = 48000, 0.25
    def load(f):
        b = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
        return np.frombuffer(b, np.float32)
    out, parts, t = [], [], 0.0
    for v in VM:
        a = load(os.path.join(EP, v['file'])); idx = np.where(np.abs(a) > 0.01)[0]
        s = max(0, idx[0] - int(0.06 * SR)); en = min(len(a), idx[-1] + int(0.12 * SR))
        a = a[s:en].copy(); fd = int(0.01 * SR); a[:fd] *= np.linspace(0, 1, fd); a[-fd:] *= np.linspace(1, 0, fd)
        parts.append(dict(key=v['key'], t0=round(t, 3), dur=round(len(a) / SR, 3), trim_start=round(float(s) / SR, 3)))
        out += [a, np.zeros(int(GAP * SR), np.float32)]; t += len(a) / SR + GAP
    y = np.clip(np.concatenate(out), -1, 1)
    w = wave.open(JOINED, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y * 32767).astype(np.int16).tobytes()); w.close()
    json.dump(parts, open(PARTS, 'w'), indent=1); print('voice', round(len(y) / SR, 2), 's')

if '--voice-only' in sys.argv or not os.path.exists(PARTS):
    join_voice()
    if '--voice-only' in sys.argv: sys.exit()
parts = {p['key']: p for p in json.load(open(PARTS))}
words = json.load(open(os.path.join(EP, 'work/voice_words_v3.json'), encoding='utf-8'))
os.makedirs(PUB, exist_ok=True)

def at(key, anchor):
    nth = 0
    if '#' in anchor: anchor, nth = anchor.split('#')[0], int(anchor.split('#')[1])
    p = parts[key]; hits = [w for w in words[key] if anchor in w['w']]
    if not hits: raise SystemExit(f'anchor not found: {key} {anchor}')
    return p['t0'] + max(0.0, hits[min(nth, len(hits) - 1)]['s'] - p['trim_start'])
def F(s): return int(round(s * FPS))
def pub(src, name):
    dst = os.path.join(PUB, name)
    if not os.path.exists(dst): shutil.copy(src, dst)
    return f'projects/fatek/ep01/v3/{name}'

def shot(sid):
    if sid.startswith('frame:'): return dict(src=pub(f'{R}/mb_frames/{sid[6:]}.jpg', sid[6:] + '.jpg'), thumb=True)
    if sid.startswith('niko:'): return dict(src=pub(f'{R}/niko_frames/{sid[5:]}.jpg', sid[5:] + '.jpg'), thumb=True)
    if sid.startswith('off:'): return dict(src=pub(f'{R}/official/{sid[4:]}', 'off_' + sid[4:]), thumb=False)
    if sid.startswith('thumb:'): return dict(src=f'projects/fatek/ep01/thumbs/{sid[6:]}.jpg', thumb=True)
    if sid.startswith('clip:'):
        f, sec = sid[5:].split('@'); return dict(src=pub(f'{R}/clips/{f}', f), thumb=True, video=True, vfrom=float(sec))
    return dict(src=pub(f'{R}/shots_v3/{sid}.png', 'page_' + sid + '.png'), thumb=False)

segs = []; t = 0
def add(kind, dur, **kw):
    global t
    segs.append(dict(kind=kind, from_=t, dur=dur, **kw)); t += dur
INTRO, STING, OUTRO = F(9.344), F(1.152), 300
s0 = parts['S00']
add('hook', F(s0['dur'] + 0.35), vFrom=F(s0['t0']), lines=[dict(at=F(at('S00', a) - s0['t0']), text=x) for a, x in HOOK],
    clips=[dict(at=max(0, F(at('S00', a) - s0['t0']) - 6), src=c) for a, c in HOOK_CLIPS])
add('intro', INTRO)
a, b = parts['OPEN'], parts['S01']
add('studio', F(b['t0'] + b['dur'] - a['t0'] + 0.25), vFrom=F(a['t0']), ad=True)          # note 22: ad sign + ad strip (once)
for it in ITEMS:
    add('sting', STING)
    p = parts[it['sec']]; dur = F(p['dur'] + 0.3); v0 = p['t0']; k = it['sec']
    first = min(at(k, fa) for fa, _, _ in it['facts']) - v0
    head = F(min(max(2.6, first - 0.2), 4.5))
    facts = [dict(at=max(head, F(at(k, an) - v0)), big=bg, small=sm) for an, bg, sm in it['facts']]
    shots = []
    for j, (sid, an) in enumerate(it['shots']):
        d = shot(sid); d['at'] = head if j == 0 else max(head, F(at(k, an) - v0)); shots.append(d)
    shots.sort(key=lambda x: x['at'])
    logos = [dict(at=F(at(k, an) - v0), src=pub(os.path.join(ML, 'public/projects/fatek/ep01/logos', lg), 'logo_' + lg)) for lg, an in it.get('logos', [])]
    badges = [dict(at=F(at(k, an) - v0), text=tx) for tx, an in it.get('badges', [])]
    add('item', dur, vFrom=F(v0), head=head, n=it['n'], title=it['title'], src=it['src'], facts=facts, shots=shots, logos=logos, badges=badges,
        qr='projects/fatek/ep01/qr.png' if it.get('qr') else '', calm=bool(it.get('calm')))
add('sting', STING)
p = parts['S99']; add('studio', F(p['dur'] + 0.3), vFrom=F(p['t0']), ticker=True)             # handles ticker moved here (S01 has the ad)
add('outro', OUTRO)

# ---- captions = the SCRIPT text (display form), timed by the Whisper words of the same piece (note 4) ----
TXT = json.load(open(os.path.join(HERE, 'tts_sections_v3.json'), encoding='utf-8'))
TXT['OPEN'] = 'أهلًا بيكم في «فاتك إيه؟»، وإليكم موجز أخبار التقنية والفنون واليوتيوب في آخر أسبوع.'
SHOW = [('مِيَّة وسبعة وستين', '167'), ('ألف وتمنمية وتسعة وخمسين', '1859'), ('عشرين نوفمبر', '20 نوفمبر'), ('سبعتاشر مليون', '17 مليون'),
        ('عشر دقايق', '10 دقايق'), ('أربعتاشر يوم', '14 يوم'), ('الساعة اتناشر', 'الساعة 12'), ('خمستاشر دقيقة', '15 دقيقة'), ('تسعين دقيقة', '90 دقيقة'),
        ('ميتين وخمسين ألف', '250 ألف'), ('مية وعشرة مليون', '110 مليون'), ('ستاشر thumbnail', '16 thumbnail'), ('حوالي مية thumbnail', 'حوالي 100 thumbnail'),
        ('أربعة بوصة', '4 بوصة'), ('أربعة وعشرين ساعة', '24 ساعة'), ('تلتمية شخص', '300 شخص'), ('تمانية ميل', '8 ميل'), ('ألف وخمسمية drone', '1500 drone'),
        ('تلاتاشر مليون', '13 مليون'), ('أربع أيام', '4 أيام'), ('ستة وعشرين نوفمبر', '26 نوفمبر'), ('تلاتين نوفمبر', '30 نوفمبر'), ('لاتنين ديسمبر', 'لـ 2 ديسمبر'),
        ('تلاتة ديسمبر', '3 ديسمبر'), ('Final Cut Pro تلاتاشر', 'Final Cut Pro 13'), ('تلاتة وعشرين لغة', '23 لغة'), ('تسعتاشر نوفمبر', '19 نوفمبر'),
        ('اتناشر نوفمبر', '12 نوفمبر'), ('حداشر يوم', '11 يوم'), ('ألفين وأربعة وعشرين', '2024'), ('مية وتلاتاشر كيلو', '113 كيلو'), ('حداشر نوفمبر', '11 نوفمبر'),
        ('مية وستاشر مليون', '116 مليون'), ('عشرين وواحد وعشرين نوفمبر', '20 و21 نوفمبر'), ('مية متحدث', '100 متحدث'), ('سبعة وعشرين دقيقة', '27 دقيقة'),
        ('MAGI 2', 'MAGI-2'), ('نَزِّلت', 'نزّلت'), ('نَزِّل', 'نزّل')]
def display(txt):
    for a, b in SHOW: txt = txt.replace(a, b)
    return txt
seg_at = {}                                                     # voice second -> is a strip at the bottom then? (ad strip / ticker)
for sg in segs:
    if sg['kind'] == 'studio' and (sg.get('ad') or sg.get('ticker')):
        st = 60 if sg.get('ad') else 30
        seg_at[(sg['vFrom'] + st) / FPS, (sg['vFrom'] + st + 210) / FPS] = True
voice_to_ep = []                                                # (voice start s, voice end s, episode frame offset)
for sg in segs:
    if sg['kind'] in ('hook', 'studio', 'item'): voice_to_ep.append((sg['vFrom'] / FPS, (sg['vFrom'] + sg['dur']) / FPS, sg['from_'] - sg['vFrom']))
def ep_frame(vs):
    for a0, a1, off in voice_to_ep:
        if a0 <= vs < a1: return F(vs) + off
    return None
caps = []
for key, p in parts.items():
    toks = display(TXT[key]).split()
    ws = words[key]
    if not ws: continue
    # proportional alignment: token i gets the time of the Whisper word at the same relative character position
    tot = sum(len(x) for x in toks); wt = sum(len(w['w'].strip()) for w in ws); acc = 0; times = []
    cum = []; c = 0
    for w in ws: cum.append((c, w['s'])); c += len(w['w'].strip())
    for x in toks:
        pos = acc / tot * wt; acc += len(x)
        tt = cum[0][1]
        for cc, ss in cum:
            if cc <= pos: tt = ss
        times.append(p['t0'] + max(0.0, tt - p['trim_start']))
    # groups: break at punctuation or after 7 words
    g = []
    for i, x in enumerate(toks):
        g.append((times[i], x))
        if len(g) >= 7 or re.search(r'[.،:؟!»]$', x) or i == len(toks) - 1:
            f0 = ep_frame(g[0][0]); end_v = times[i + 1] if i + 1 < len(toks) else p['t0'] + p['dur']
            f1 = ep_frame(min(end_v, p['t0'] + p['dur']) - 0.02)
            if f0 is not None and f1 is not None and f1 > f0:
                g_end = min(end_v, p['t0'] + p['dur'])
                top = any(g[0][0] < a1 and g_end > a0 for (a0, a1) in seg_at)   # overlaps the strip time at all -> above the strip
                caps.append(dict(from_=f0, to=f1, top=top, words=[dict(t=ep_frame(tt) or f0, w=w) for tt, w in g]))
            g = []
caps.sort(key=lambda c: c['from_'])
for i in range(len(caps) - 1): caps[i]['to'] = min(caps[i]['to'], caps[i + 1]['from_'])
props = dict(presenter='projects/fatek/ep01/v3/presenter.mp4', voice='projects/fatek/ep01/v3/voice.wav', segs=segs, total=t, caps=caps)
if not os.path.exists(os.path.join(PUB, 'voice.wav')): shutil.copy(JOINED, os.path.join(PUB, 'voice.wav'))
json.dump(props, open(os.path.join(HERE, 'props_ep01_v3.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
# SRT for YouTube (exact script text)
def ts(fr):
    ms = int(fr / FPS * 1000); return f'{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}'
open(os.path.join(EP, 'output', 'ep01_review_03.srt'), 'w', encoding='utf-8').write(
    '\n'.join(f'{i + 1}\n{ts(c["from_"])} --> {ts(c["to"])}\n{" ".join(w["w"] for w in c["words"])}\n' for i, c in enumerate(caps)))
print('segments', len(segs), 'total', t, 'frames =', round(t / FPS, 1), 's | captions', len(caps))
