"""Shorts v2 layouts 03-07 (imported by shorts2_props.py)."""
from shorts2_lib import *
from shorts2_reg import short

# ---------------------------------------------------------------- 03 (notes 9-11)
@short(3, 'ai_video_bill', 'فيديو كامل بالـ AI.. كلفني كام؟')
def s03():
    s = Short([(1261.55, 1277.6), (450.05, 465.7)])            # note 9: from 0:06 straight to the prices; note 11: Higgsfield credits + pricing video
    s.words = [w for w in s.words if w['w'] != 'Create،']
    it = []; p2 = s.t(450.05)
    it.append(hub(420, 420, 'اشتراكات شهرية', 0.05, p2 - 0.1, emo='spiral_calendar', size=34))
    rows = [('Claude', 'claude.svg', 20, '$20'), ('ElevenLabs', 'elevenlabs.png', 6, '$6'), ('HeyGen', 'heygen.ico', 29, '$29'), ('Suno', 'suno.png', 10, '$10')]
    for i, (wd, lg, v, val) in enumerate(rows):
        it.append(dict(k='bar', at=s.w(wd), out=p2 - 0.1, x0=990, y=540 + i * 105, val=v / 29, w=520, logo=LG(lg), value=val))
    it.append(dict(k='bar', at=s.w('وHiggsfield'), out=p2 - 0.1, x0=990, y=540 + 4 * 105, val=0.0, w=520, logo=LG('higgsfield.png'), value='كريدت'))
    tf = s.w('والمجاني')
    it.append(text(540, 1075, 'ببلاش على جهازك', tf, p2 - 0.1, size=34, color='#4CD37A'))
    free = [('Whisper', 'whisper.png'), ('Blender', 'blender.svg'), ('Remotion', 'remotion.png'), ('HyperFrames', 'hyperframes.ico'), ('ffmpeg', 'ffmpeg.ico'), ('ComfyUI', 'comfyui.png')]
    for i, (n, lg) in enumerate(free):   # note 10: the logos of the free tools
        it.append(icon(820 - (i % 3) * 280, 1180 + (i // 3) * 160, s.w(n, after=tf - 0.5), p2 - 0.1, logo=LG(lg), size=82, label=n, ls=24))
    # part 2: Higgsfield shows the price of every generation before you pay (note 11)
    tv = s.w('وأنا')
    it.append(icon(420, 430, p2 + 0.05, tv - 0.1, logo=LG('higgsfield.png'), size=100, label='Higgsfield'))
    it.append(icon(540, 610, s.w('تكلفته'), tv - 0.1, emo='money_bag', size=90, label='التكلفة قبل ما تدفع', ls=28))
    tsd = s.w('Seedance'); tkl = s.w('Kling')
    it.append(dict(k='bar', dir='v', at=tsd, out=tv - 0.1, x=720, base=1250, h=360, w=200, val=1.0, logo=LG('seedance.ico'), label='Seedance 2.5 · 5s', value='80'))
    it.append(dict(k='bar', dir='v', at=tkl, out=tv - 0.1, x=340, base=1250, h=360, w=200, val=0.2, logo=LG('kling.png'), label='Kling 4.0 · 5s', value='16'))
    it.append(text(540, 1395, 'كريدت لكل توليدة', tsd + 0.3, tv - 0.1, size=28, color='#c9c2b0'))
    it.append(card(540, 740, 820, V5 + 'channel__thumb_10UXB0cT4Ss.jpg', tv, label='فيديو كامل عن تسعيرة Higgsfield'))
    it.append(card(540, 1235, 250, V5 + 'channel__qr_10UXB0cT4Ss.png', tv + 0.4, ar=1, label='امسح الكود', ls=26, bw=8))
    # v2 note 11: his talking twin in the circle the whole short; v2 note 12: ends on his last word (0:32), the CTA right after (no silent hold)
    return s, it, {'face': twin_face(S2 + 'twin_short03.mp4', s.dur)}

# ---------------------------------------------------------------- 04 (v1 notes 12-14; v2 notes 13-16: LOVED — one growing map, camera walks down)
BOOK = [(0.0, 1.70, 'الفصل الأول'), (1.70, 3.54, 'في صباح يومٍ هادي،'), (3.54, 5.60, 'فتح الولد الكتاب القديم.')]   # the audiobook voice (Whisper, from 641.2)
def book_lines(o, v0, vb=641.2):
    """the book lines on output time for a piece that starts at v11 second v0 at output o"""
    return [[round(max(o, o + vb + a - v0), 2), round(o + vb + b - v0, 2), t] for a, b, t in BOOK if vb + b > v0 + 0.2]
@short(4, 'book_to_audiobook', 'حوّلت كتاب لكتاب صوتي بجملة')
def s04():
    s = Short([(643.0, 647.5), (618.5, 640.08), (640.12, 647.5), (591.88, 600.28)])   # note 14: the silence 0:33-0:38 cut
    it = []; p2 = s.t(618.5); p3 = s.t(640.12); p4 = s.t(591.88)
    # hook: the real result plays (book -> headphones) + v2 note 16: the PAGE being read, the line heard now is marked
    it.append(icon(780, 560, 0.05, p2 - 0.1, emo='closed_book', size=140))
    it.append(link(650, 560, 420, 560, 0.3, p2 - 0.1, arrow=True, sw=8))
    it.append(icon(300, 560, 0.6, p2 - 0.1, emo='headphone', size=140))
    it.append(dict(k='page', at=0.3, out=p2 - 0.1, x=540, y=760, w=820, head='كتاب صوتي.. بصوت متولّد', lines=book_lines(0, 643.0), size=40))
    # ONE mind map that grows: book + me travelling -> folder -> Claude Code -> OCR + TTS -> chapters; the camera walks down it
    tB = s.w('كتاب', after=p2); tT = s.w('السفرية'); tF = s.w('فولدر'); tC = s.w('Claude', after=p2); tL = s.w('مكتبات')
    tO = s.w('OCR'); tS = s.w('TTS'); tCh = s.w('فصول')
    it.append(hub(420, 420, 'كتاب ← كتاب صوتي', p2, emo='books', size=34))
    it.append(icon(800, 620, tB, emo='closed_book', size=130, label='عندي كتاب'))
    # his talking face inside a plane window (v11 batch window 618.815 starts at batch second 53.82; sound checked 0 ms)
    it.append(dict(k='window', at=tT, x=300, y=650, w=300, h=380, label='السفرية الجاية', face='projects/aiworld/v6/avatar_gen/avatar_batch_v11.mp4',
                   skip=round(53.82 + (618.5 - 618.815) + (tT - p2), 3), fw=560, fl=-190, ft=-50))
    it.append(link(800, 755, 800, 880, tF - 0.2, arrow=True))
    it.append(icon(800, 960, tF, emo='file_folder', size=120, label='أحطه في فولدر'))
    it.append(link(690, 960, 410, 960, tC, arrow=True))
    it.append(icon(300, 960, tC, logo=LG('claude.svg'), size=120, label='Claude Code: حوّله لصوت'))
    it.append(link(300, 1085, 300, 1220, tL, arrow=True))
    it.append(icon(780, 1300, tO, emo='page_facing_up', size=100, label='OCR: يقرا الصفحات', ls=28))
    it.append(link(390, 1300, 650, 1300, tO, arrow=True, op=0.7))
    it.append(icon(300, 1300, tS, emo='speaker_high_volume', size=100, label='TTS: كلام ← صوت', ls=28))
    it.append(link(300, 1410, 300, 1560, tCh - 0.2, arrow=True))
    for i in range(3):
        it.append(icon(780 - i * 240, 1640, tCh + 0.25 * i, emo='headphone', size=100, label=f'فصل {i + 1}.mp3', ls=28))
    # «تعالوا نسمع النتيجة»: chapter 1 plays = the page again, the line heard now marked
    it.append(dict(k='page', at=p3 + 0.9, out=p4 - 0.1, x=540, y=1900, w=820, head='فصل 1.mp3', lines=book_lines(p3, 640.12), size=40))
    it.append(icon(540, 2330, s.w('Claude', after=p4), logo=LG('claude.svg'), size=100, label='Claude Code'))
    it.append(icon(820, 2330, s.w('Codex', after=p4), logo=LG('openai-codex.png'), size=100, label='Codex'))
    it.append(icon(260, 2330, s.w('Cursor', after=p4), logo=LG('cursor.png'), size=100, label='Cursor'))
    it.append(icon(540, 2590, s.w('برنامج', after=p4), emo='gear', size=90, label='برنامج على قد احتياجك', bob=True))
    cam = [[tL - 0.2, 0], [tCh - 0.4, 420], [p3 + 0.5, 820], [p4, 1250]]
    # v2 note 14: his talking twin in the circle while he talks (batch windows, sound checked 0 ms)
    # v3 review note 2: while the book plays (0:00-0:03, 0:29-0:34) NO still face — the circle leaves and comes back when he talks
    face, cov = batch_face(s, fill='hide')
    return s, it, {'cam': cam, 'face': face}

# ---------------------------------------------------------------- 05 (note 15: calm, organised, explaining)
@short(5, 'ai_skills', 'الـ AI بينسى كل حاجة.. إلا لو')
def s05():
    s = Short([(967.59, 979.03), (915.421, 934.79), (945.23, 953.23), (979.53, 989.39)])
    it = []; p2 = s.t(915.421); p3 = s.t(945.23); p4 = s.t(979.53)
    tI = s.w('الفكرة')
    # hook: the real chain
    it.append(icon(800, 460, tI, emo='light_bulb', size=110, label='الفكرة'))
    it.append(link(680, 460, 420, 460, tI + 0.3, arrow=True))
    it.append(icon(300, 460, tI + 0.5, emo='notebook', size=110, label='الـ skill'))
    it.append(card(330, 850, 440, V5 + 'v10__skill_content.mp4', s.w('كتبتلي'), ar=1280 / 842, label='السكريبت بأسلوبي', skip=0))
    it.append(card(800, 860, 250, V5 + 'v10__playmobil_short.mp4', s.w('Playmobil'), ar=9 / 16, label='لقطات Playmobil', skip=0))
    it.append(icon(540, 1310, s.w('مشاهدة'), emo='eyes', size=100, label='31 ألف مشاهدة · 4 منصات'))
    # the map: SKILL.md in the middle, its parts around it (one picture, the camera walks down to it)
    Y = 1300
    it.append(hub(420, Y + 430, 'SKILL.md = كراسة خبرة', p2 + 0.1, emo='notebook', size=34))
    br = [(800, Y + 620, 'خطوات', 'footprints', 'خطوات الشغل'), (300, Y + 620, 'والقواعد', 'triangular_ruler', 'القواعد'),
          (800, Y + 880, 'سكريبتات', 'gear', 'سكريبتات'), (300, Y + 880, 'وأمثلة', 'framed_picture', 'أمثلة'),
          (800, Y + 1140, 'بتعمله', 'repeat_button', 'اللي بتعمله كل مرة'), (300, Y + 1140, 'غلطاتك', 'warning', 'من غلطاتك')]
    for x, y, wd, e, lab in br:
        t = s.w(wd, after=p2)
        it.append(link(420, Y + 470, x, y - 60, t, op=0.55, sw=4)); it.append(icon(x, y, t, emo=e, size=100, label=lab, ls=28))
    it.append(icon(540, Y + 1340, s.w('الصفر'), emo='rocket', size=90, label='مش بيبدأ من الصفر', bob=True))
    # the real example: our video maker (its skill + 20 styles)
    Y2 = 2550; tm = s.w('maker', after=p3)
    # v2 note 18: on «الـ video maker» only, once the camera has arrived (no in-and-out)
    it.append(icon(540, Y2 + 480, tm, emo='clapper_board', size=90, label='الـ video maker بتاعنا'))
    for i in range(5):   # v2 note 20 (general): real style covers at their real shape, not a squeezed strip
        it.append(card(860 - i * 160, Y2 + 720, 150, S2 + f'styles/cover_{["07", "08", "13", "16", "19"][i]}.jpg', s.w('وعشرين', after=p3) + i * 0.12, ar=9 / 16))
    it.append(text(540, Y2 + 900, '20 ستايل برقم', s.w('وعشرين', after=p3) + 0.4, size=30, color='#E9B949'))
    it.append(icon(780, Y2 + 1030, s.w('عجب', after=p3), emo='thumbs_up', size=100, label='اللي عجب علي'))
    it.append(dict(k='lines', at=s.w('عجب', after=p3) + 0.4, x=780, y=Y2 + 1150, w=260, n=5))   # v2 note 19: a long list under it
    it.append(icon(300, Y2 + 1030, s.w('غلطة', after=p3), emo='no_entry', size=100, label='غلطة متتكررش'))
    it.append(dict(k='lines', at=s.w('غلطة', after=p3) + 0.4, x=300, y=Y2 + 1150, w=260, n=5))
    # don't write it yourself: tell Claude
    Y3 = 3700
    tc = s.w('Claude', after=p4)
    it.append(icon(800, Y3 + 520, s.w('شات', after=p4), emo='speech_balloon', size=110, label='خلّصت شات أو فيديو'))
    it.append(link(680, Y3 + 520, 420, Y3 + 520, tc, arrow=True))
    it.append(icon(300, Y3 + 520, tc, logo=LG('claude.svg'), size=110, label='حوّل ده لـ skill'))
    it.append(link(300, Y3 + 660, 300, Y3 + 800, s.w('يكتبها', after=p4), arrow=True))
    it.append(icon(300, Y3 + 900, s.w('يكتبها', after=p4), emo='notebook', size=110, label='SKILL.md اتحفظ'))
    it.append(icon(780, Y3 + 900, s.w('الجاية', after=p4), emo='repeat_button', size=110, label='المرة الجاية يبدأ من هنا'))
    cam = [[p2, Y], [p3 - 0.9, Y2 + 120], [p4, Y3]]
    ex = {'cam': cam}
    face, cov = batch_face(s)
    if face: ex['face'] = face
    return s, it, ex

# ---------------------------------------------------------------- 06 (note 16)
@short(6, 'zero_to_474k', '3 سنين من غير فيديو.. وبعدين 474 ألف')
def s06():
    s = Short([(1048.65, 1059.59), (993.85, 1048.61), (1062.65, 1075.67)])
    it = []; p2 = s.t(993.85); p3 = s.t(1062.65)
    # hook: the result from the dashboards
    it.append(card(540, 600, 760, V5 + 'pdf13__p25_1.png', s.w('داشبورد'), ar=1.8, label='من داشبورد كل منصة'))
    it.append(text(540, 960, '474 ألف مشاهدة في شهر', s.w('أربعمية'), size=56, color='#E9B949'))
    it.append(card(780, 1200, 400, V5 + 'pdf13__p28_3.png', s.w('Genjutsu'), ar=1.79, label='ريل من فيديو Genjutsu', ls=28))
    it.append(card(300, 1200, 400, V5 + 'pdf13__p23_2.png', s.w('ميتين'), ar=2.02, label='253 ألف على فيسبوك', ls=28))
    # the problem (map around «المشكلة»)
    Y = 1300
    it.append(hub(420, Y + 420, 'كان فين؟', p2 + 0.1, emo='hourglass_not_done', size=36))
    # v2 notes 21-22: his REAL photos: at work as a software tester (PaySky) + standing in a lecture, under the icons
    tI = s.w('الإنترو')   # the 2 photos + their icons stay together until the camera walks on
    it.append(icon(800, Y + 560, s.w('software'), tI - 0.4, emo='briefcase', size=80, label='software tester · full-time', ls=26))
    it.append(card(800, Y + 800, 400, V5 + 'pdf13__p03_1.png', s.w('software') + 0.3, tI - 0.4, ar=709 / 515))
    it.append(icon(300, Y + 560, s.w('وقت', after=p2), tI - 0.4, emo='hourglass_not_done', size=80, label='مفيش وقت للمونتاج', ls=26))
    it.append(card(300, Y + 800, 400, V5 + 'pdf13__p03_2.png', s.w('وقت', after=p2) + 0.3, tI - 0.4, ar=668 / 473))
    it.append(icon(540, Y + 1080, s.w('سنين', after=p2), emo='spiral_calendar', size=90, label='3 سنين من غير فيديو', ls=28))
    tc = s.w('كورسات')
    for i, f in enumerate(['pdf13__p03_7.png', 'pdf13__p05_7.png', 'pdf13__p03_8.png']):
        it.append(card(820 - i * 280, Y + 1320, 250, V5 + f, tc + 0.15 * i, ar=1.79))
    it.append(text(540, Y + 1435, '3 كورسات على الرف', tc + 0.2, size=28))
    it.append(card(540, Y + 1610, 300, V5 + 'pdf13__p03_9.png', s.w('الإنترو'), ar=1.79, label='إنترو جاهز من 2023', ls=26))
    for d in it[-6:]:
        pass
    # everything by hand
    Y2 = 2700; th = s.w('بإيدي')
    it.append(hub(420, Y2 + 420, 'كل حاجة بإيدي', th, emo='raised_hand', size=36))
    hand = [('pdf13__p04_8.png', 2.5, 'المونتاج'), ('pdf13__p02_4.png', 1.83, 'الكروما'), ('pdf13__p04_2.png', 1.76, 'الـ VFX'), ('pdf13__p04_4.png', 1.88, 'الموشن فريم فريم')]
    for i, (f, ar, lab) in enumerate(hand):
        wd = {0: 'المونتاج', 1: 'والكروما', 2: 'VFX', 3: 'والموشن'}[i]
        it.append(card(780 if i % 2 == 0 else 300, Y2 + 640 + (i // 2) * 330, 420, V5 + f, s.w(wd, after=th), ar=ar, label=lab, ls=28))
    it.append(icon(540, Y2 + 1300, s.w('full-time', after=th), emo='briefcase', size=90, label='+ شغل full-time', ls=28))
    # what was built with Claude Code (map)
    Y3 = 4100; tb = s.w('اتبنى')
    it.append(hub(400, Y3 + 400, 'اتبنى بـ Claude Code', tb, logo=LG('claude.svg'), size=32))
    t1 = s.w('أولاً'); t2 = s.w('تانياً'); t3 = s.w('تالتاً'); t4 = s.w('ورابعاً')
    it.append(num(990, Y3 + 520, 1, t1)); it.append(icon(540, Y3 + 520, t1, emo='clapper_board', size=80, label='video maker: عشرين ستايل برقم', ls=26))
    for i in range(5):   # v2 note 20: the real covers at their real shape (was a squeezed strip)
        it.append(card(860 - i * 160, Y3 + 800, 150, S2 + f'styles/cover_{["07", "08", "13", "16", "19"][i]}.jpg', t1 + 0.3 + i * 0.12, ar=9 / 16))
    it.append(num(990, Y3 + 960, 2, t2)); it.append(card(540, Y3 + 1110, 480, V5 + 'v10__skill_content.mp4', t2, ar=1280 / 842, label='skill بتكتب السكريبت بأسلوبي', ls=28, skip=0))
    Y4 = 5400
    it.append(num(990, Y4 + 430, 3, t3)); it.append(icon(540, Y4 + 430, t3, emo='outbox_tray', size=100, label='publisher: حوالي 28 فيديو في الأسبوع', ls=28))
    for i, lg in enumerate(['youtube.png', 'instagram.ico', 'facebook.png', 'tiktok.png']):
        it.append(icon(750 - i * 140, Y4 + 640, t3 + 0.8 + 0.15 * i, logo=LG(lg), size=80))
    it.append(num(990, Y4 + 820, 4, t4)); it.append(card(300, Y4 + 990, 180, V5 + 'v10__script_rec_0.mp4', t4, ar=478 / 850, label='كومنت ← DM', ls=26, skip=0))
    it.append(icon(760, Y4 + 900, t4 + 0.3, logo=LG('instagram.ico'), size=100, label='أوتوميشن إنستجرام', ls=28))
    tco = s.w('كورس', after=t4)
    it.append(card(760, Y4 + 1290, 340, V5 + 'pdf13__p05_7.png', tco, ar=1.78, label='كورس ساعتين', ls=26))
    it.append(icon(540, Y4 + 1290, tco + 0.6, emo='right_arrow', size=60))
    it.append(text(300, Y4 + 1290, '31 شورت', tco + 1.0, size=56, color='#E9B949'))
    # the lessons
    Y5 = 6700
    it.append(hub(420, Y5 + 420, 'الدروس', p3, emo='light_bulb', size=36))
    tr = s.w('بتتكرر', after=p3); ta = s.w('يكتب', after=p3); te = s.w('ego', after=p3)
    it.append(icon(800, Y5 + 620, tr, emo='repeat_button', size=100, label='اللي بيتكرر'))
    it.append(link(690, Y5 + 620, 410, Y5 + 620, tr + 0.4, arrow=True))
    it.append(icon(300, Y5 + 620, tr + 0.6, emo='robot', size=100, label='يتأتمت'))
    it.append(icon(800, Y5 + 900, ta, emo='writing_hand', size=100, label='الـ AI يكتب السكريبت'))
    it.append(link(690, Y5 + 900, 410, Y5 + 900, ta + 0.5, arrow=True))
    it.append(icon(300, Y5 + 900, ta + 1.0, emo='gear', size=100, label='السكريبت يشتغل.. توفير'))
    it.append(icon(540, Y5 + 1200, te, emo='thinking_face', size=110, label='مفيش مكان للـ ego'))
    cam = [[p2, Y], [s.w('الإنترو') - 0.4, Y + 420], [th - 0.3, Y2], [tb - 0.3, Y3], [t3 - 0.3, Y4], [tco - 0.5, Y4 + 300], [p3, Y5]]
    ex = {'cam': cam}
    face, cov = batch_face(s)
    if face: ex['face'] = face
    return s, it, ex

# ---------------------------------------------------------------- 07 (v1 notes 17-18; v2 notes 24-26)
@short(7, 'ai_world_map', 'عالم الـ AI كله في 6 قطع')
def s07():
    s = Short([(31.74, 66.46)])
    s.words = [w for i, w in enumerate(s.words) if not (i and w['w'] == s.words[i - 1]['w'])]   # «كل كل» / «صور صور» / «يلا يلا» once in the captions
    it = []; tq = s.w('القطع')
    VF = 'projects/aiworld/shorts/v916/'
    it.append(card(540, 790, 520, VF + 'clip_006_C01.mp4', 0.05, s.w('كل') - 0.05, ar=9 / 16, skip=0.05, loop=False))
    it.append(card(540, 790, 520, VF + 'look_jet.mp4', s.w('كل'), tq - 0.1, ar=9 / 16, skip=0.05, loop=False))
    it.append(icon(800, 1330, s.w('قطعة'), tq - 0.1, emo='puzzle_piece', size=80, label='كل قطعة ليها شغلانة', ls=26))
    it.append(icon(280, 1330, s.w('ناقصة'), tq - 0.1, emo='no_entry', size=80, label='قطعة ناقصة = مش هتطير', ls=26))
    # the 6 families: v2 note 24 the dashed jet behind them; v2 note 25 all 6 there from the start as dark silhouettes, each lights up on its number
    it.append(hub(420, 420, 'الطيارة = 6 قطع', tq, emo='airplane', size=34))
    it.append(dict(k='jet', at=tq, y=900, dy=0, s=1.45))
    fams = [('واحد', 'artist_palette', 'التوليد'), ('اتنين', 'brain', 'الـ LLMs والـ agents'), ('تلاتة', 'scroll', 'السكريبتات'),
            ('أربعة', 'electric_plug', 'الـ MCP'), ('خمسة', 'notebook', 'الـ skills'), ('وستة', 'person_raising_hand', 'الإنسان')]
    for i, (wd, e, lab) in enumerate(fams):
        t = s.w(wd, after=tq); x = 760 if i % 2 == 0 else 320; y = 680 + (i // 2) * 290
        it.append(num(x, y - 112, i + 1, t, size=50)); it.append(icon(x, y, tq + 0.3, emo=e, size=110, label=lab, sil=t))
    # v2 note 26: no old «full video» card at the end — our CTA comes right after
    return s, it, {}
