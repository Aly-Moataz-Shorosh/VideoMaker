"""Props for comp `fatek-episode` — ep03 (week 5 -> 11 Dec 2026). Run from tools/recipes/fatek after prep_ep03.py (joined voice/presenter).
ep03: hook has no presenter circle (S00 not rendered), the 20 contest films run as a 'winners' board right after S04.
hook -> intro (no captions) -> OPEN (fixed clip, its own sound) -> studio S01 (date + ad) -> [sting -> item]* -> sting -> S99 (ticker) -> outro.
Hook ends EXACTLY at the trimmed end of S00 (no tail of the next piece before the intro). Captions = the SCRIPT text on Whisper word times."""
import json, os, subprocess, re, shutil, sys
sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__)); VM = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
EP = os.path.join(VM, 'projects', 'النشرة الأسبوعية', '2026-12-12 ep03')
ML = os.path.join(VM, 'motion-library'); PUB = os.path.join(ML, 'public', 'projects', 'fatek', 'ep03')
R = os.path.join(EP, 'research')
sys.path.insert(0, HERE)
from ep03_data import HOOK, HOOK_CLIPS, ITEMS, DATE, WEEK, PLACE, COUNTRY, WIN_SEC, NO_COUNTRY, VO
FPS = 30
parts = {p['key']: p for p in json.load(open(os.path.join(EP, 'assets/voice/ep03_parts.json')))}
words = json.load(open(os.path.join(EP, 'assets/voice/words_check.json'), encoding='utf-8'))
words['S99'] = json.load(open(os.path.join(EP, 'assets/voice/s99/words_check.json'), encoding='utf-8'))['S99']
HALLU = ('اشتركوا', 'القناة', 'موسيقى')                                        # Whisper adds these on the silence at the end
for k, ws in words.items():
    while ws and any(h in ws[-1]['w'] for h in HALLU) and ws[-1]['s'] > parts[k]['dur'] + parts[k]['trim_start'] - 1.5: ws.pop()
os.makedirs(PUB, exist_ok=True)
STRIP = '.،,:؟?!»«'

def at(key, anchor):
    nth = 0
    if '#' in anchor: anchor, nth = anchor.split('#')[0], int(anchor.split('#')[1])
    p = parts[key]
    if anchor.startswith('='): hits = [w for w in words[key] if w['w'].strip().strip(STRIP) == anchor[1:]]
    else: hits = [w for w in words[key] if anchor in w['w']]
    if not hits: raise SystemExit(f'anchor not found: {key} {anchor}')
    return p['t0'] + max(0.0, hits[min(nth, len(hits) - 1)]['s'] - p['trim_start'])
def F(s): return int(round(s * FPS))
def pub(src, name):
    dst = os.path.join(PUB, name)
    if not os.path.exists(dst): shutil.copy(src, dst)
    return f'projects/fatek/ep03/{name}'

def shot(sid):
    kind, _, rest = sid.partition(':')
    if not rest:
        assert os.path.exists(os.path.join(PUB, f'page_{sid}.png')), sid
        return dict(src=f'projects/fatek/ep03/page_{sid}.png', thumb=False)
    if kind == 'pub':
        assert os.path.exists(os.path.join(ML, 'public', rest)), rest
        return dict(src=rest, thumb=True)
    if kind == 'clip':
        f, sec = rest.split('@'); assert os.path.exists(os.path.join(ML, 'public', f)), f
        return dict(src=f, thumb=True, video=True, vfrom=float(sec), rel=True)    # starts ON its word
    raise SystemExit('shot kind? ' + sid)
def logo(spec):
    ep, f = spec.split(':'); return f'projects/fatek/{ep}/logos/{f}'

segs = []; t = 0
def add(kind, dur, **kw):
    global t
    segs.append(dict(kind=kind, from_=t, dur=dur, **kw)); t += dur
INTRO, STING, OUTRO, OPEN = F(9.344), F(1.152), 300, F(5.0667)
s0 = parts['S00']
hook_lines = [dict(at=F(at('S00', a) - s0['t0']), text=x) for a, x in HOOK]
clips = [dict(at=max(0, F(at('S00', a) - s0['t0']) - 6), src=c) for a, c in HOOK_CLIPS]
assert clips[1]['at'] < 121, clips                                              # clip 1 is 4.04 s: switch before it ends (no empty frame)
add('hook', F(s0['dur']), vFrom=F(s0['t0']), lines=hook_lines, clips=clips, noFace=True)    # ends on the trimmed end of the last word (Aly: no tail)
add('intro', INTRO)
add('open', OPEN, date=DATE)
b = parts['S01']; add('studio', F(b['dur'] + 0.35), vFrom=F(b['t0']), ad=True, adSignOnly=True, date=DATE)
AD_STRIP = segs[-2]['from_'] + 30                                            # ad strip: starts on the OPEN clip, ends inside S01 (210 frames)
for it in ITEMS:
    add('sting', STING)
    p = parts[it['sec']]; dur = F(p['dur'] + 0.3); v0 = p['t0']; k = it['sec']
    first = min(at(k, fa) for fa, _, _ in it['facts']) - v0
    head = F(min(max(2.6, first - 0.2), 4.5))
    facts = [dict(at=max(head, F(at(k, an) - v0)), big=bg, small=sm) for an, bg, sm in it['facts']]
    shots = []
    for j, sh in enumerate(it['shots']):
        sid, an = sh[0], sh[1]; opt = sh[2] if len(sh) > 2 else {}
        d = shot(sid); d.update(opt); d['at'] = head if j == 0 else max(head, F(at(k, an) - v0)); shots.append(d)
    shots.sort(key=lambda x: x['at'])
    logos = [dict(at=F(at(k, an) - v0), src=logo(lg)) for lg, an in it.get('logos', [])]
    badges = [dict(at=F(at(k, an) - v0), text=tx) for tx, an in it.get('badges', [])]
    qrs = [dict(at=max(head, F(at(k, an) - v0)), src=f'projects/fatek/ep03/{q}') for q, an in it.get('qrs', [])]
    add('item', dur, vFrom=F(v0), head=head, n=it['n'], title=it['title'], src=it['src'], facts=facts, shots=shots, logos=logos, badges=badges,
        qrs=qrs, calm=bool(it.get('calm')), date=DATE)
    for h in it.get('holds', []):                                          # note 3: the product's own video with its sound, no voice
        hs, hfrom, hdur, hlab = h[:4]; assert os.path.exists(os.path.join(ML, 'public', hs)), hs
        vo = VO.get(os.path.basename(hs)[:-4])                             # note 5 (Aly): presenter voice over the product video, its sound ducks under it
        if vo:
            vf = f'projects/fatek/ep03/vo/{vo}.wav'; vd = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0',
                 os.path.join(ML, 'public', vf)], capture_output=True, text=True).stdout)
            assert 0.5 + vd + 0.8 <= hdur, (hs, vd, hdur)
            vo = dict(vo=vf, voAt=F(0.5), voDur=F(vd))
        add('hold', F(hdur), clipSrc=hs, clipFrom=hfrom, label=hlab, **({'sub': h[4]} if len(h) > 4 else {}), **(vo or {}))
    for wdir, sub, wtitle, wsec in ([('higgsfield_winners', 'win', 'الأفلام الكسبانة في Higgsfield Talent Contest', WIN_SEC)] if it.get('winners') else []) + \
            ([('festival_winners', 'fest', 'الأفلام الكسبانة في Global Film Festival', 5.9)] if it.get('festival') else []):
        W = json.load(open(os.path.join(EP, 'research', wdir, 'winners.json'), encoding='utf-8'))
        films = []
        for w in W:
            loc = w.get('location_on_profile') or ''
            if loc in NO_COUNTRY: loc = ''
            ctry = next((ar for en, ar in COUNTRY.items() if en in loc), '')
            if loc and not ctry: raise SystemExit('country? ' + loc)
            films.append(dict(src=f'projects/fatek/ep03/{sub}/{w["n"]:02d}_clip.mp4', qr=f'projects/fatek/ep03/{sub}/{w["n"]:02d}_qr.png', title=w['title'],
                              place=PLACE[w['place']], prize=f'${w["prize"]:,}', country=ctry, handle=w['handle']))
            if w.get('not_winner'):                                        # Aly 2026-12-12: «حط الفيلم بتاعي و وضح انه مكسبش»
                films[-1].update(place='فيلمي أنا · كان مشترك في المسابقة', prize='مكسبش 🙂', lost=True)
        add('winners', F(wsec) * len(films), per=F(wsec), films=films, boardTitle=wtitle)
add('sting', STING)
p = parts['S99']; add('studio', F(p['dur'] + 0.3), vFrom=F(p['t0']), ticker=True, date=DATE)
add('outro', OUTRO)

# ---- captions = the SCRIPT text (display form), timed by the Whisper words of the same piece ----
TXT = {}
for line in open(os.path.join(EP, 'assets/voice/tts_sections.txt'), encoding='utf-8'):
    if '|' in line: k, x = line.rstrip('\n').split('|', 1); TXT[k] = x
TXT['S00'] = TXT.pop('S00a') + ' ' + TXT.pop('S00b')
TXT['S99'] = 'ده كان فاتك إيه؟ المصادر كلها في الوصف، ولو فيه خبر شايف إننا لازم نتكلم عنه اكتبوا في الكومنت. نتقابل السبت الجاي إن شاء الله. سلام.'
SHOW = [('مِتين ألف دولار', '200 ألف دولار'), ('مِيّة وخمسين ألف', '150 ألف'), ('ميت ألف', '100 ألف'), ('نُص مليون دولار', '500 ألف دولار'),
        ('GPT ستة نقطة تلاتة', 'GPT-6.3'), ('Nano Banana three', 'Nano Banana 3'), ('eight K', '8K'), ('ميتين ألف دولار', '200 ألف دولار'),
        ('مية وخمسين ألف', '150 ألف'), ('مية ألف', '100 ألف'), ('اتنين الضهر', '2 الضهر'), ('تلات أضعاف', '3 أضعاف'), ('لحد تلات', 'لحد 3'),
        ('Anthropy', 'ANTHROPY'),
        ('ألفين وسبعة وعشرين', '2027'), ('ألفين وستة وعشرين', '2026'), ('ألفين وعشرين', '2020'), ('ألفين وتسعة وعشرين', '2029'),
        ('ألفين وتلاتة وتلاتين', '2033'), ('ألفين وتمانية وعشرين', '2028'), ('ألفين وأربعة وتلاتين', '2034'),
        ('تسعة وعشرين نوفمبر', '29 نوفمبر'), ('لأربعة ديسمبر', 'لـ 4 ديسمبر'), ('تلاتين نوفمبر', '30 نوفمبر'), ('تلاتة ديسمبر', '3 ديسمبر'),
        ('اتنين وخمسين ألف', '52 ألف'), ('ستة وتسعين سنة', '96 سنة'), ('مية وتمانية وخمسين مليار', '158 مليار'),
        ('تسعة وتسعين ونص في المية', '99.5%'), ('ألف ومية وواحد وتمانين', '1181'), ('مية وواحد وأربعين', '141'),
        ('أربعمية وخمستاشر مليون', '415 مليون'), ('تلاتة وتمانين مليون', '83 مليون'), ('مية وتسعة وأربعين مليون', '149 مليون'),
        ('سبعين لغة', '70 لغة'), ('ألفين صوت', '2000 صوت'), ('تلاتين لغة', '30 لغة'), ('ست دقايق', '6 دقايق'),
        ('تلاتة وسبعين في المية', '73%'), ('خمسة وعشرين فيديو', '25 فيديو'), ('عشر ساعات', '10 ساعات'), ('Seed Audio واحد ونص', 'Seed Audio 1.5'),
        ('عدد اتنين', 'عدد 2'), ('نَزِّلت', 'نزّلت'), ('نَزِّل', 'نزّل'), ('عَرّاف', 'عرّاف')]
def display(txt):
    for a, b2 in SHOW: txt = txt.replace(a, b2)
    # «و» / «ب» / «ل» glued to a Latin word reads like «g» after bidi (Brad Pittg): give it its own space
    return re.sub(r'(^|\s)([وبل])([A-Za-z])', r'\1\2 \3', txt)
strip_ep = [(AD_STRIP, AD_STRIP + 210)]                             # EPISODE frames when a strip uses the bottom (ad strip / ticker)
for sg in segs:
    if sg['kind'] == 'studio' and sg.get('ticker'): strip_ep.append((sg['from_'] + 30, min(sg['from_'] + 240, sg['from_'] + sg['dur'])))
voice_to_ep = [(sg['vFrom'] / FPS, (sg['vFrom'] + sg['dur']) / FPS, sg['from_'] - sg['vFrom']) for sg in segs if sg['kind'] in ('hook', 'studio', 'item')]
seg_end = {}                                                      # voice second -> episode frame where its segment ends (captions never cross it)
def ep_frame(vs):
    for a0, a1, off in voice_to_ep:
        if a0 <= vs < a1: return F(vs) + off, F(a1) + off
    return None, None
caps = []
for key, p in parts.items():
    toks = display(TXT[key]).split(); ws = words[key]
    if not ws: continue
    tot = sum(len(x) for x in toks); wt = sum(len(w['w'].strip()) for w in ws); acc = 0; times = []
    cum = []; c = 0
    for w in ws: cum.append((c, w['s'])); c += len(w['w'].strip())
    for x in toks:
        pos = acc / tot * wt; acc += len(x); tt = cum[0][1]
        for cc, ss in cum:
            if cc <= pos: tt = ss
        times.append(p['t0'] + max(0.0, tt - p['trim_start']))
    g = []
    for i, x in enumerate(toks):
        g.append((times[i], x))
        if len(g) >= 7 or re.search(r'[.،:؟!»]$', x) or i == len(toks) - 1:
            f0, fend = ep_frame(g[0][0]); end_v = times[i + 1] if i + 1 < len(toks) else p['t0'] + p['dur']
            f1, _ = ep_frame(min(end_v, p['t0'] + p['dur']) - 0.02)
            if f0 is not None and f1 is not None and f1 > f0:
                caps.append(dict(from_=f0, to=min(f1, fend), top=False, words=[dict(t=ep_frame(tt)[0] or f0, w=w) for tt, w in g]))
            g = []
caps.sort(key=lambda c: c['from_'])
for c in caps: c['top'] = any(c['from_'] < a1 and c['to'] > a0 for a0, a1 in strip_ep)
for i in range(len(caps) - 1): caps[i]['to'] = min(caps[i]['to'], caps[i + 1]['from_'])
# no caption may touch the intro / open / sting / outro (Aly: no caption over the intro)
quiet = [(s['from_'], s['from_'] + s['dur']) for s in segs if s['kind'] in ('intro', 'open', 'sting', 'outro', 'winners', 'hold')]
for c in caps:
    for a0, a1 in quiet:
        assert not (c['from_'] < a1 and c['to'] > a0), ('caption over', c)
props = dict(presenter='projects/fatek/ep03/presenter.mp4', voice='projects/fatek/ep03/voice.wav', segs=segs, total=t, caps=caps,
             week=WEEK, adStrip=AD_STRIP)
json.dump(props, open(os.path.join(HERE, 'props_ep03.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
def ts(fr):
    ms = int(fr / FPS * 1000); return f'{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}'
os.makedirs(os.path.join(EP, 'output'), exist_ok=True)
open(os.path.join(EP, 'output', 'ep03.srt'), 'w', encoding='utf-8').write(
    '\n'.join(f'{i + 1}\n{ts(c["from_"])} --> {ts(c["to"])}\n{" ".join(w["w"] for w in c["words"])}\n' for i, c in enumerate(caps)))
# Aly 2026-12-12: «خلي الافلام كلها تحت عنوان واحد للمسابقة الاولى و عنوان واحد للمسابقة التانية»
CH_CONTEST = {'Talent': 'Higgsfield Talent Contest: النتيجة والأفلام الكسبانة', 'Global': 'Higgsfield Global Film Festival: الأفلام الكسبانة + فيلمي'}
chap = [(s['from_'], CH_CONTEST['Talent'] if any(x.get('winners') for x in ITEMS if x['n'] == s.get('n')) else s['title']) for s in segs if s['kind'] == 'item'] + \
       [(s['from_'], CH_CONTEST['Global']) for s in segs if s['kind'] == 'winners' and 'Global' in s['boardTitle']]
chap.sort()
json.dump(chap, open(os.path.join(HERE, 'chapters_ep03.json'), 'w', encoding='utf-8'), ensure_ascii=False)
print('segments', len(segs), 'total', t, 'frames =', round(t / FPS, 1), 's | captions', len(caps))
