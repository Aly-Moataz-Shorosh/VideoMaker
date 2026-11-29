"""Build props for comp `fatek-episode` (ep01). Timeline: HOOK -> INTRO -> STUDIO(open+welcome) -> [STING -> item(studio head + board)]* -> STUDIO(S99) -> OUTRO.
All voice comes from ONE joined file (assets/voice/ep01_voice_all.wav); the presenter video was rendered on the same file, so
presenter time == voice time. Fact cards appear on their word (Whisper word times of each piece minus its trimmed lead)."""
import json, os, shutil, sys, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__)); EP = os.path.dirname(HERE)
ML = os.path.abspath(os.path.join(EP, '..', '..', '..', 'motion-library')); PUB = os.path.join(ML, 'public', 'projects', 'fatek', 'ep01')
sys.path.insert(0, HERE)
from ep01_data import HOOK, ITEMS
FPS = 30
parts = {p['key']: p for p in json.load(open(os.path.join(EP, 'assets/voice/ep01_voice_parts.json')))}
words = json.load(open(os.path.join(EP, 'work/voice_words_v2.json'), encoding='utf-8'))
os.makedirs(os.path.join(PUB, 'shots'), exist_ok=True); os.makedirs(os.path.join(PUB, 'thumbs'), exist_ok=True)

def at(key, anchor, nth=0):
    """voice-file second (in the joined file) where `anchor` is said inside piece `key`"""
    if '#' in anchor: anchor, nth = anchor.split('#')[0], int(anchor.split('#')[1])
    p = parts[key]; hits = [w for w in words[key] if anchor in w['w']]
    if not hits: raise SystemExit(f'anchor not found: {key} {anchor}')
    return p['t0'] + max(0.0, hits[min(nth, len(hits) - 1)]['s'] - p['trim_start'])

def F(s): return int(round(s * FPS))

# assets -> public
for it in ITEMS:
    for sid, _ in it['shots']:
        if sid.startswith('thumb:'): continue
        if sid.startswith('frame:'):
            dst = os.path.join(PUB, 'shots', sid[6:] + '.jpg')
            if not os.path.exists(dst): shutil.copy(os.path.join(EP, 'research/mb_frames', sid[6:] + '.jpg'), dst)
            continue
        dst = os.path.join(PUB, 'shots', sid + '.png')
        if not os.path.exists(dst): shutil.copy(os.path.join(EP, 'research/shots', sid + '.png'), dst)
    for vid in it.get('thumbs', []):
        dst = os.path.join(PUB, 'thumbs', vid + '.jpg')
        if not os.path.exists(dst):
            for q in ('maxresdefault', 'hqdefault'):
                try: urllib.request.urlretrieve(f'https://i.ytimg.com/vi/{vid}/{q}.jpg', dst); break
                except Exception: pass
    if it.get('qr') and not os.path.exists(os.path.join(PUB, 'qr.png')):
        import qrcode; qrcode.make(it['qr'], border=1, box_size=12).save(os.path.join(PUB, 'qr.png'))
for it in ITEMS:
    if it.get('logo') and not os.path.exists(os.path.join(PUB, it['logo'])): shutil.copy(os.path.join(ML, '..', 'brand', 'logos-tools', it['logo']), os.path.join(PUB, it['logo']))
for f in ['intro_v13.mp4', 'sting_v12.mp4']:
    if not os.path.exists(os.path.join(PUB, f)): shutil.copy(os.path.join(ML, 'out', f), os.path.join(PUB, f))
if not os.path.exists(os.path.join(PUB, 'voice.wav')): shutil.copy(os.path.join(EP, 'assets/voice/ep01_voice_all.wav'), os.path.join(PUB, 'voice.wav'))

segs = []; t = 0
def add(kind, dur, **kw):
    global t
    segs.append(dict(kind=kind, from_=t, dur=dur, **kw)); t += dur

INTRO, STING, OUTRO = F(9.344), F(1.152), 300
s0 = parts['S00']
add('hook', F(s0['dur'] + 0.35), vFrom=F(s0['t0']), lines=[dict(at=F(at('S00', a) - s0['t0']), text=x) for a, x in HOOK])
add('intro', INTRO)
a, b = parts['OPEN'], parts['S01']
add('studio', F(b['t0'] + b['dur'] - a['t0'] + 0.25), vFrom=F(a['t0']), ticker=True)
for i, it in enumerate(ITEMS):
    add('sting', STING)
    p = parts[it['sec']]; dur = F(p['dur'] + 0.3); v0 = p['t0']
    first = min(at(it['sec'], fa) for fa, _, _ in it['facts']) - v0
    head = F(min(max(2.6, first - 0.2), 4.5))           # studio head: until just before the first fact card
    facts = [dict(at=max(head, F(at(it['sec'], an) - v0)), big=bg, small=sm) for an, bg, sm in it['facts']]
    shots = [dict(at=max(head, F(at(it['sec'], an) - v0)) if k else head, src=(f'projects/fatek/ep01/thumbs/{sid[6:]}.jpg' if sid.startswith('thumb:') else f'projects/fatek/ep01/shots/{sid[6:]}.jpg' if sid.startswith('frame:') else f'projects/fatek/ep01/shots/{sid}.png'), thumb=sid.startswith(('thumb:', 'frame:')))
             for k, (sid, an) in enumerate(it['shots'])]
    add('item', dur, vFrom=F(v0), head=head, n=it['n'], title=it['title'], src=it['src'], facts=facts, shots=shots,
        thumbs=[f'projects/fatek/ep01/thumbs/{v}.jpg' for v in it.get('thumbs', [])], qr='projects/fatek/ep01/qr.png' if it.get('qr') else '',
        logo=('projects/fatek/ep01/' + it['logo']) if it.get('logo') else '', calm=bool(it.get('calm')))
add('sting', STING)
p = parts['S99']; add('studio', F(p['dur'] + 0.3), vFrom=F(p['t0']), ticker=False)
add('outro', OUTRO)
props = dict(presenter='projects/fatek/ep01/presenter.mp4', voice='projects/fatek/ep01/voice.wav', segs=segs, total=t)
json.dump(props, open(os.path.join(EP, 'work/props_ep01.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('segments', len(segs), 'total', t, 'frames =', round(t / FPS, 1), 's')
