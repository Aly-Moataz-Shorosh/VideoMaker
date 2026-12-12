"""Props for the ep03 NEWS reels (comp fatek-reel, style 31) — Aly 2026-12-12: «اعمل ريل للخبر الاول… ريل للخبر الرابع… الخامس…
وريل للسادس و السابع بس السابع هات السياق بتاع الحلقة اللي فاتت و دي».
Zero HeyGen credits: the episode's presenter render + voice (vFrom of the item), its shots/facts/logos/QRs/captions, then the item's HOLDS
(the product's own video with its sound + the presenter's voice-over line, captioned), then the CTA end card.
Item 7 (update) gets a PRE part: the same story from ep02 (ep02 presenter + voice, cut on silences 351.36-369.0 s, found by matching the
published ep02 audio youtu.be/0cpk5annqXw?t=376 against ep02/voice.wav; words by Whisper, text corrected by hand).
Usage: python make_reels_ep03.py -> tools/recipes/fatek/reel_ep03_<n>.json"""
import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(os.path.join(HERE, 'props_ep03.json'), encoding='utf-8'))
R = os.path.join(HERE, '..', '..', '..', 'projects', 'النشرة الأسبوعية', '2026-12-12 ep03', 'research', 'reels')
VOW = json.load(open(os.path.join(R, 'vo_words_whisper.json'), encoding='utf-8'))
VO_TEXT = {   # the exact TTS lines (one call, 2026-12-12); Whisper gives the times only
    'vo_astra': 'وده فيديو OpenAI نفسه، وبيقولوا إن كل اللي فيه معمول بـ Astra.',
    'vo_thumbs': 'ودي YouTube وهي بتعلن عن الـ dynamic thumbnails.',
    'vo_nb3': 'هنا طلب منه يغيّر الخط بس، والباقي فضل زي ما هو.',
    'vo_cora': 'وهنا Cora بتعمل خطة حملة كاملة لبراند من طلب واحد.',
    'vo_duet': 'وده Claude Duet، بيكمّل الشغل وانت ماشي في الشارع.'}
END = dict(thumb='projects/fatek/ep03/ep03_thumb.jpg', qr='projects/fatek/ep03/qr_ep03.png',   # youtu.be/E2M110u7L-s
           name='فاتك إيه؟ · الحلقة 3', count='فيها 8 أخبار',
           line='لو عايز تشوف النشرة بتاعت الأسبوع كاملة، خش على الحلقة من الـ QR ده', dur=150)


def spread(text, w, t0):
    """script words on the Whisper time line (by character position), frames from t0"""
    words = text.split(); a, b = w[0][1], w[-1][2]; tot = sum(len(x) for x in words); c = 0; out = []
    for x in words:
        out.append(dict(t=round(t0 + (a + (b - a) * c / tot) * 30), w=x)); c += len(x)
    return out


def item_reel(n):
    segs = P['segs']; k = next(i for i, s in enumerate(segs) if s['kind'] == 'item' and s.get('n') == n); it = segs[k]
    a, d = it['from_'], it['dur']
    shots = []
    for j, s in enumerate(it['shots']):
        x = dict(at=0 if j == 0 else s['at'], src=s['src'])
        if s.get('video'): x.update(video=True, vfrom=s.get('vfrom', 0))
        shots.append(x)
    caps = [dict(from_=c['from_'] - a, to=min(c['to'], a + d) - a, words=[dict(t=w['t'] - a, w=w['w']) for w in c['words']])
            for c in P['caps'] if a <= c['from_'] < a + d - 15]
    lead = [c for c in P['caps'] if a - 60 <= c['from_'] < a]
    if lead and caps:
        c = lead[-1]; e = caps[0]['from_']; m = len(c['words'])
        caps.insert(0, dict(from_=0, to=e, words=[dict(t=round(q * e / max(1, m)), w=w['w']) for q, w in enumerate(c['words'])]))
    holds = []
    for s in segs[k + 1:]:
        if s['kind'] != 'hold': break
        h = dict(dur=s['dur'], src=s['clipSrc'], clipFrom=s.get('clipFrom', 0), label=s.get('label', ''), sub=s.get('sub', ''), caps=[])
        if s.get('vo'):
            key = os.path.basename(s['vo'])[:-4]
            ws = spread(VO_TEXT[key], VOW[key], s['voAt'])
            h.update(vo=s['vo'], voAt=s['voAt'], voDur=s['voDur'], caps=[dict(from_=s['voAt'], to=s['voAt'] + s['voDur'] + 12, words=ws)])
        holds.append(h)
    return dict(presenter=P['presenter'], voice=P['voice'], bed='projects/fatek/bed_A.wav', vFrom=it['vFrom'], dur=d,
                title=it['title'], src=it['src'], shots=shots, facts=it.get('facts', []), logos=it.get('logos', []), qrs=it.get('qrs', []),
                caps=caps, holds=holds, end=END)


# ---- ep02 context for item 7 (cars): voice 351.36 .. 369.0 s of ep02/voice.wav ----
V0 = 351.36
LINES = [(351.26, 'وفي أمريكا، الكونجرس اتفق على قانون', [351.26, 351.86, 352.28, 352.94, 353.22, 353.34]),
         (353.70, 'يمنع العربيات المتصلة بالنت اللي ليها علاقة بالصين', [353.70, 354.10, 354.56, 355.06, 355.40, 355.68, 355.84, 356.12]),
         (356.48, 'وكمان روسيا وإيران وكوريا الشمالية', [356.48, 357.30, 357.76, 358.30, 358.66]),
         (359.18, 'ومعاها الـ software والقطع', [359.18, 359.98, 359.98, 360.44]),
         (360.92, 'والتصويت ممكن يبقى الأسبوع الجاي في مجلس النواب', [360.92, 361.74, 361.96, 362.16, 362.44, 362.68, 362.76, 363.02]),
         (363.52, 'وبعده مجلس الشيوخ، ولو عدّى', [363.52, 363.98, 364.24, 364.64, 365.38]),
         (365.80, 'قيود العربيات والـ software تبدأ 2027', [365.80, 366.20, 366.76, 366.76, 367.34, 367.76])]
END0 = 369.0
f = lambda t: max(0, round((t - V0) * 30))
pcaps = []
for i, (t, txt, ts) in enumerate(LINES):
    ws = txt.split(); assert len(ws) == len(ts), txt
    to = LINES[i + 1][0] if i + 1 < len(LINES) else END0
    pcaps.append(dict(from_=f(t), to=f(to), words=[dict(t=f(x), w=w) for w, x in zip(ws, ts)]))
PRE7 = dict(presenter='projects/fatek/ep02/presenter.mp4', voice='projects/fatek/ep02/voice.wav', vFrom=round(V0 * 30), dur=f(END0),
            title='أمريكا والعربيات الصيني', src='cbtnews.com (عن Bloomberg)', tag='من الحلقة اللي فاتت · 5 ديسمبر',
            shots=[dict(at=0, src='projects/fatek/ep02/page_car_cbt.png')],
            facts=[dict(at=f(354.10), big='عربيات متصلة بالنت', small='الصين · روسيا · إيران · كوريا الشمالية'),
                   dict(at=f(360.92), big='التصويت: الأسبوع الجاي', small='النواب ← الشيوخ'),
                   dict(at=f(365.80), big='القيود من 2027', small='لو القانون عدّى')],
            logos=[], qrs=[], caps=pcaps)

HOOK_FROM = 100.0   # seconds in astra_intro.mp4 (the hold plays 108-114 s at the end, so the hook takes an earlier moment)
TITLES = {4: 'الثمبنيل بقى بيتحرك', 5: 'Nano Banana 3 + Canva Cora', 7: 'تحديث: العربيات الصيني'}   # short, no «و» between English words
for n in (1, 4, 5, 6, 7):
    r = item_reel(n)
    if n in TITLES: r['title'] = TITLES[n]
    if n == 1:   # hook = the end video that OpenAI says is all made with Astra (its own sound), then the news
        h = r['holds'][0]
        r['hook'] = dict(src=h['src'], clipFrom=HOOK_FROM, dur=96, text='الفيديو ده كله معمول بالـ AI؟ 🤯', label=h['label'])
    if n == 7:
        r['pre'] = [PRE7]; r['tag'] = 'الجديد · 9 ديسمبر'
    out = os.path.join(HERE, f'reel_ep03_{n}.json'); json.dump(r, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    tot = sum(x['dur'] for x in r.get('pre', [])) + r['dur'] + sum(h['dur'] for h in r['holds']) + r['end']['dur']
    print(n, r['title'], '| frames', tot, '=', round(tot / 30, 1), 's | holds', len(r['holds']), '| caps', len(r['caps']), '| pre', len(r.get('pre', [])))
