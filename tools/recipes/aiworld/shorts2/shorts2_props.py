"""Shorts v2 props (Aly's shorts review 2026-11-28, review_shorts_notes.md notes 1-31). One function per short = its pieces (v11 s)
+ its items on output seconds, built on the spoken words. Run from work/:  python -X utf8 scripts/shorts2_props.py [N ...]
-> shorts2/props_NN.json (+ printed overlap count, must be 0). Render: scripts/render_shorts2.sh N ..."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from shorts2_lib import *

OUT = os.path.join(WORK, 'shorts2'); os.makedirs(OUT, exist_ok=True)
FACE_C = dict(x=935, y=205, r=100)   # the talking circle (top right), the title sits left of it
from shorts2_reg import SHORTS, short

# ---------------------------------------------------------------- 01 (notes 1-5)
@short(1, 'not_the_real_aly', 'ده مش أنا.. ده الـ AI')
def s01():
    s = Short([(0.02, 11.569), (209.176, 220.16)])          # note 5: «القاعدة» piece removed
    TW = S2 + 'twin_short01.mp4'                               # HeyGen portrait twin on THIS short's voice (note 1: lips in sync)
    it = []
    tF = s.w('الوش'); tV = s.w('والصوت'); tP = s.w('والمكان'); tG = s.w('كله'); p2 = s.t(209.176)
    # 0 → «الوش»: the twin big, red AI stamp on «مش هو الحقيقي»
    it.append(card(540, 860, 560, TW, 0, tF - 0.1, ar=9 / 16, skip=0, loop=False, pos='50% 30%'))
    it.append(stamp(540, 1180, s.w('مش'), tF - 0.1, size=130))
    # note 2: the 3 stay one above the other; the face = the talking twin (in sync), red AI stamp instead of «كله متولّد»
    it.append(card(540, 500, 330, TW, tF, p2, h=330, skip=tF, loop=False, pos='50% 28%', label='الوش'))
    it.append(icon(800, 845, tV, p2, emo='studio_microphone', size=100, label='الصوت'))
    it.append(wave(430, 845, tV + 0.2, p2, w=440, h=110))
    it.append(card(540, 1170, 560, V5 + 'studio_look_v2__plate_S4g_empty.png', tP, p2, label='المكان'))
    it.append(stamp(540, 830, tG, p2, size=170, rot=-14))
    # note 3: HeyGen stays; the original 15 s clip (right) -> arrow -> the generated twin saying these words (left); alternatives small
    tH = s.w('HeyGen'); tD = s.w('digital'); tL = s.w('وتقدر')
    it.append(icon(540, 375, tH, tL - 0.1, logo=LG('heygen.ico'), size=100, label='HeyGen'))
    it.append(card(790, 830, 400, V5 + 'v7__real_room_take_6s.mp4', tD, tL - 0.1, label='الفيديو الأصلي (15 ث)', skip=0))
    it.append(link(575, 830, 470, 830, tD + 0.4, tL - 0.1, arrow=True, sw=7))
    it.append(card(300, 840, 270, TW, tD + 0.6, tL - 0.1, ar=9 / 16, skip=tD + 0.6, loop=False, pos='50% 30%', label='النسخة المولّدة'))
    alts = [('synthesia.png', 'Synthesia'), ('d-id.png', 'D-ID'), ('hedra.png', 'Hedra'), ('captions.png', 'Captions'), ('promoat.png', 'Promoat')]
    it.append(text(540, 1215, 'بدايل:', tD + 1.0, tL - 0.1, size=28, color='#c9c2b0'))
    for i, (f, n) in enumerate(alts):
        it.append(icon(880 - i * 170, 1300, tD + 1.1 + i * 0.12, tL - 0.1, logo=LG(f), size=62, label=n, ls=22))
    # note 4: the 6 looks ALL stay, big grid 2x3, small white title under each (no pill)
    it.append(hub(540, 380, 'looks', tL, logo=LG('heygen.ico'), size=34))
    looks = [('v9__look9_studio.mp4', 'الستوديو'), ('v9__look9_beach.mp4', 'البحر'), ('v10__look10_podcast.mp4', 'ستوديو بودكاست'),
             ('v10__look10_presenter_wide.mp4', 'مقدم واقف'), ('v9__look9_jungle.mp4', 'في الغابة'), ('v9__look9_burj_pullback.mp4', 'جلابية فوق برج خليفة')]
    for i, (f, n) in enumerate(looks):
        it.append(card(790 if i % 2 == 0 else 290, 590 + (i // 2) * 312, 450, V5 + f, tL + 0.25 + i * 0.3, label=n, ls=26, skip=0))
    return s, it, {}

# ---------------------------------------------------------------- 02 (notes 7-8)
@short(2, 'ai_avatar_3_tests', 'جربنا 3 طرق نعمل نسخة مني')
def s02():
    s = Short([(224.92, 238.04)])                               # note 7: only 0:03-0:16 of the old short
    it = [hub(540, 370, '3 محاولات', 0.1, emo='test_tube', size=38)]
    rows = [  # (word that starts the row, word of the result, before, before label, after, after label, badge)
        ('صورة', 'الحركة', V5 + 'v10__blueroom_photo.jpg', 'صورة واحدة', V5 + 'v9__blueroom_before.mp4', 'الحركة زيادة', '✗'),
        ('فيديو', 'البق', V5 + 'v10__realroom_before.mp4', 'فيديو حقيقي', V5 + 'v9__test03_lipsync_16x9.mp4', 'البق بس اتغير', '✗'),
        ('twin', 'الأحسن', V5 + 'v7__real_room_take_6s.mp4', 'فيديو 15 ثانية', V5 + 'avatar_clips_v2_gen__avatar_012_C02.mp4', 'الـ twin', '✓')]
    after = 0
    for i, (w0, w1, bsrc, blab, asrc, alab, badge) in enumerate(rows):
        t0 = s.w(w0, after=after + 0.3 if i else 0); t1 = max(t0 + 0.6, s.w(w1, after=t0)); after = t0
        y = 570 + i * 360
        it.append(num(530, y - 50, i + 1, t0))
        it.append(card(790, y, 400, bsrc, t0, label=blab, skip=0))
        it.append(link(578, y + 20, 482, y + 20, t0 + 0.3, arrow=True, sw=7))
        it.append(card(270, y, 400, asrc, t1, label=alab, skip=0, badge=badge, border='#4CD37A' if badge == '✓' else None))
    return s, it, {}

import shorts2_specs_a, shorts2_specs_b, shorts2_specs_c   # noqa: E402  (03-24 register themselves)

def build(n):
    slug, title, fn = SHORTS[n]
    s, items, extra = fn()
    # the camera walks down the map: what leaves the screen (or would sit under the title) fades out while the camera moves
    for tc, yc, *_ in extra.get('cam', []):
        for d in items:
            b = box(d) or ((min(d['x1'], d['x2']), min(d['y1'], d['y2']), max(d['x1'], d['x2']), max(d['y1'], d['y2'])) if d['k'] == 'link' else None)
            if not b or d['at'] > tc or d.get('out', 1e9) <= tc: continue
            if b[1] - yc < 300 or b[3] - yc > 1460: d['out'] = round(tc + 0.5, 3)
    props = dict(fps=25, duration=round(s.dur + extra.get('hold', 0), 3), title=title, items=items, words=s.words, cam=extra.get('cam', []))
    for k in ('bg', 'bgVideo', 'dim', 'face', 'end', 'capTop'):
        if k in extra: props[k] = extra[k]
    nb = check(items, props['duration'], props['cam'], name=f'#{n:02d}')
    json.dump(dict(props=props, pieces=s.pieces, slug=slug), open(os.path.join(OUT, f'props_{n:02d}.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    json.dump(props, open(os.path.join(OUT, f'vprops_{n:02d}.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    print(f'#{n:02d} {slug}: {props["duration"]:.1f}s, {len(items)} items, problems {nb}')

if __name__ == '__main__':
    for n in [int(x) for x in sys.argv[1:]] or sorted(SHORTS): build(n)
