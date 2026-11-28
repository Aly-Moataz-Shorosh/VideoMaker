"""Shorts v2 props (Aly's shorts review 2026-11-28, review_shorts_notes.md notes 1-31). One function per short = its pieces (v11 s)
+ its items on output seconds, built on the spoken words. Run from work/:  python -X utf8 scripts/shorts2_props.py [N ...]
-> shorts2/props_NN.json (+ printed overlap count, must be 0). Render: scripts/render_shorts2.sh N ..."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from shorts2_lib import *

OUT = os.path.join(WORK, 'shorts2'); os.makedirs(OUT, exist_ok=True)
FACE_C = dict(x=935, y=205, r=100)   # the talking circle (top right), the title sits left of it
from shorts2_reg import SHORTS, short
LINE_LEN = float(json.load(open(os.path.join(WORK, '../assets/ai/heygen/shorts_v3/line02.json'), encoding='utf-8'))['len']) if os.path.exists(os.path.join(WORK, '../assets/ai/heygen/shorts_v3/line02.json')) else 3.4

# ---------------------------------------------------------------- 01 (v1 notes 1-5, v2 notes 1-9)
LOOKS3 = S2 + 'looks3/'   # the 6 looks lip-synced on the SAME words (v2 note 7), made by Sync on each look clip (assets/ai/elevenlabs/shorts_v3)
@short(1, 'not_the_real_aly', 'ده مش أنا.. ده الـ AI')
def s01():
    # v3 note 71: his name said right («علي شُرُش», his pick on ElevenLabs, voice Hakayetna) twice, ON THE CURRENT VIDEO (Aly: no new face):
    # piece 1 = voice01_fixed.wav (12.36 s: new «أهلاً أنا علي شُرُش» + the original middle + new «بإشراف علي شُرُش», NOT sped up:
    # sped-up the name sounds «شورش» again); the existing twin is only slowed in those 2 windows (1.50->2.12 s, 1.32->1.82 s) = twin_short01retimed.mp4
    FIX = 'assets/ai/elevenlabs/name_test/voice01_fixed.wav'
    s = Short([(0, 12.36, FIX), (209.176, 220.16)])
    old = Short([(0.02, 11.569, 'voice')])
    def nt(t):   # old piece-1 time -> new time
        return t * 2.12 / 1.50 if t < 1.50 else t + 0.62 if t < 9.92 else 10.54 + (t - 9.92) * 1.82 / 1.32
    s.words = [dict(a=round(nt(w['a']), 3), b=round(nt(min(w['b'], 11.24)), 3), w=w['w']) for w in old.words if w['a'] < 11.2] +               [w for w in s.words if w['a'] >= 12.36 - 0.01]
    TW = S2 + 'twin_short01retimed.mp4'
    it = []
    tF = s.w('الوش'); tV = s.w('والصوت'); tP = s.w('والمكان'); tG = s.w('كله'); p2 = s.t(209.176)
    # v2 note 1: 0 -> «الوش» = the twin FULL frame (not a frame in the middle)
    it.append(card(540, 960, 1080, TW, 0, tF - 0.05, ar=9 / 16, skip=0, loop=False, full=True))
    it.append(stamp(540, 1180, s.w('مش'), tF - 0.1, size=130))
    # v2 notes 3-5: bigger; the face frame closer; the red AI stamp thuds (sfx added by build())
    it.append(card(540, 520, 400, TW, tF, p2, h=400, skip=tF, loop=False, pos='50% 22%', zs=2.0, zo='50% 24%', label='الوش'))
    it.append(icon(820, 900, tV, p2, emo='studio_microphone', size=125, label='الصوت'))
    it.append(wave(420, 900, tV + 0.2, p2, w=500, h=130))
    it.append(card(540, 1225, 640, V5 + 'studio_look_v2__plate_S4g_empty.png', tP, p2, label='المكان'))
    it.append(stamp(540, 880, tG, p2, size=190, rot=-14))
    # v2 note 6: the HeyGen scene bigger
    tH = s.w('HeyGen'); tD = s.w('digital'); tL = s.w('وتقدر')
    it.append(icon(540, 380, tH, tL - 0.1, logo=LG('heygen.ico'), size=120, label='HeyGen'))
    it.append(card(790, 800, 470, V5 + 'v7__real_room_take_6s.mp4', tD, tL - 0.1, label='الفيديو الأصلي (15 ث)', skip=0))
    it.append(link(553, 800, 470, 800, tD + 0.4, tL - 0.1, arrow=True, sw=8))
    it.append(card(290, 820, 330, TW, tD + 0.6, tL - 0.1, ar=9 / 16, skip=tD + 0.6, loop=False, pos='50% 30%', label='النسخة المولّدة'))
    alts = [('synthesia.png', 'Synthesia'), ('d-id.png', 'D-ID'), ('hedra.png', 'Hedra'), ('captions.png', 'Captions'), ('promoat.png', 'Promoat')]
    it.append(text(540, 1200, 'بدايل:', tD + 1.0, tL - 0.1, size=30, color='#c9c2b0'))
    for i, (f, n) in enumerate(alts):
        it.append(icon(880 - i * 170, 1300, tD + 1.1 + i * 0.12, tL - 0.1, logo=LG(f), size=78, label=n, ls=24))
    # v2 notes 7-8: the 6 looks ALL say these words with the same mouth (lip-synced on this piece), bigger
    it.append(hub(540, 380, 'looks', tL, logo=LG('heygen.ico'), size=34))
    names = ['الستوديو', 'البحر', 'ستوديو بودكاست', 'مقدم واقف', 'في الغابة', 'جلابية فوق برج خليفة']
    t6 = s.t(215.34)   # v3 note 72: the 6 looks come in TOGETHER, each saying the line in sync; the sound = his voice only (no chorus)
    for i, n in enumerate(names):
        it.append(card(785 if i % 2 == 0 else 295, 580 + (i // 2) * 322, 480, LOOKS3 + f'look{i}.mp4', t6, label=n, ls=26, skip=0, loop=False))
    return s, it, {}

# ---------------------------------------------------------------- 02 (v1 notes 7-8, v2 note 10)
@short(2, 'ai_avatar_3_tests', 'جربنا 3 طرق نعمل نسخة مني')
def s02():
    LINE = 'assets/ai/heygen/shorts_v3/line02.wav'          # the twin says «وكل ده متولّد بـ HeyGen» (HeyGen, his voice); 1.2 s of quiet before it
    s = Short([(224.92, 238.04), (0, LINE_LEN, LINE)])
    lw = ['وكل', 'ده', 'متولّد', 'بـHeyGen.']; t0 = s.t(224.92) + 13.12 + 1.2; ln = (LINE_LEN - 1.2) / len(lw)
    s.words += [dict(a=round(t0 + i * ln, 3), b=round(t0 + (i + 1) * ln - 0.03, 3), w=w) for i, w in enumerate(lw)]
    it = [hub(540, 370, '3 محاولات', 0.1, emo='test_tube', size=38)]
    rows = [
        ('صورة', 'الحركة', V5 + 'v10__blueroom_photo.jpg', 'صورة واحدة', V5 + 'v9__blueroom_before.mp4', 'الحركة زيادة', '✗'),
        ('فيديو', 'البق', V5 + 'v10__realroom_before.mp4', 'فيديو حقيقي', V5 + 'v9__test03_lipsync_16x9.mp4', 'البق بس اتغير', '✗'),
        ('twin', 'الأحسن', V5 + 'v7__real_room_take_6s.mp4', 'فيديو 15 ثانية', V5 + 'avatar_clips_v2_gen__avatar_012_C02.mp4', 'الـ twin', '✓')]
    after = 0
    for i, (w0, w1, bsrc, blab, asrc, alab, badge) in enumerate(rows):
        t0_ = s.w(w0, after=after + 0.3 if i else 0); t1 = max(t0_ + 0.6, s.w(w1, after=t0_)); after = t0_
        y = 570 + i * 360
        it.append(num(530, y - 50, i + 1, t0_))
        it.append(card(790, y, 400, bsrc, t0_, label=blab, skip=0))
        it.append(link(578, y + 20, 482, y + 20, t0_ + 0.3, arrow=True, sw=7))
        it.append(card(270, y, 400, asrc, t1, label=alab, skip=0, badge=badge, border='#4CD37A' if badge == '✓' else None))
    # v2 note 10: the videos keep playing, then «وكل ده متولّد بـ HeyGen» + the HeyGen logo, then the CTA
    it.append(icon(250, 370, t0, logo=LG('heygen.ico'), size=80))
    return s, it, {}

import shorts2_specs_a, shorts2_specs_b, shorts2_specs_c   # noqa: E402  (03-24 register themselves)

def build(n):
    slug, title, fn = SHORTS[n]
    s, items, extra = fn()
    # the camera walks down the map: what leaves the screen (or would sit under the title) fades out while the camera moves
    for tc, yc, *_ in extra.get('cam', []):
        for d in items:
            b = box(d) or ((min(d['x1'], d['x2']), min(d['y1'], d['y2']), max(d['x1'], d['x2']), max(d['y1'], d['y2'])) if d['k'] == 'link' else None)
            if not b or d['at'] >= tc - 0.05 or d.get('out', 1e9) <= tc: continue   # v2 note 18: never an item that arrives WITH the move
            top = 300 if not extra.get('face') else (400 if b[2] > 700 else 300)   # under the talking circle = leaves too
            if b[1] - yc < top or b[3] - yc > 1460: d['out'] = round(tc + 0.3, 3)
    props = dict(fps=25, duration=round(s.dur + extra.get('hold', 0), 3), title=title, items=items, words=s.words, cam=extra.get('cam', []))
    for k in ('bg', 'bgVideo', 'bgSkip', 'dim', 'face', 'end', 'capTop'):
        if k in extra: props[k] = extra[k]
    nb = check(items, props['duration'], props['cam'], name=f'#{n:02d}', face=props.get('face'), bgface=props.get('bg') == 'face')
    # sound effects on output seconds: the stamp thud on every red stamp (v2 note 5) + any the short asks for
    sfx = [dict(t=d['at'], f='sfx/stamp.wav', g=0.9) for d in items if d['k'] == 'stamp'] + extra.get('sfx', [])
    json.dump(dict(props=props, pieces=s.pieces, slug=slug, sfx=sfx), open(os.path.join(OUT, f'props_{n:02d}.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    json.dump(props, open(os.path.join(OUT, f'vprops_{n:02d}.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    print(f'#{n:02d} {slug}: {props["duration"]:.1f}s, {len(items)} items, problems {nb}')

if __name__ == '__main__':
    for n in [int(x) for x in sys.argv[1:]] or sorted(SHORTS): build(n)
