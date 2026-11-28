"""Shorts v3 layouts 08-13 (imported by shorts2_props.py). v2 review notes in review_shorts_v2_notes.md."""
from shorts2_lib import *
from shorts2_reg import short

# ---------------------------------------------------------------- 08 (v1 notes 19-21; v2 notes 27-29)
@short(8, 'mcp_bridge', 'قلت لـ Claude ابني كوبري على النيل')
def s08():
    s = Short([(864.76, 872.69), (836.884, 855.07), (884.67, 898.95)])
    it = []; p2 = s.t(836.884); p3 = s.t(884.67)
    face = twin_face(S2 + 'twin_short08.mp4', s.dur)            # his generated face in a circle the WHOLE short
    # hook: Blender MCP builds the bridge
    it.append(card(540, 620, 860, V5 + 'v10__blender_mcp_build.mp4', s.w('Blender'), p2 - 0.1, label='Blender MCP', skip=0))
    it.append(card(540, 1160, 600, V5 + 'blockouts_v6__bridge_static_blockout.mp4', s.w('كوبري'), p2 - 0.1, label='كوبري على النيل', skip=0))
    # the map: AI <-> plug <-> any program / any website (v2 note 27), then the loop of how it works
    tA = s.w('MCP', after=p2 - 0.2); tP = s.w('برنامج', after=p2)
    it.append(icon(860, 480, tA, p3 - 0.1, logo=LG('claude.svg'), size=100, label='أي AI'))
    it.append(link(790, 480, 700, 480, tA + 0.3, p3 - 0.1, sw=6))
    it.append(icon(630, 480, tA + 0.3, p3 - 0.1, emo='electric_plug', size=100, label='MCP'))
    it.append(link(560, 480, 450, 480, tP, p3 - 0.1, sw=6))
    it.append(icon(390, 480, tP, p3 - 0.1, emo='desktop_computer', size=100, label='أي برنامج'))
    it.append(link(560, 520, 210, 520, tP + 0.3, p3 - 0.1, sw=4, op=0.6))
    it.append(icon(170, 480, tP + 0.3, p3 - 0.1, emo='globe_with_meridians', size=100, label='أي موقع'))
    tT = s.w('أدواته'); tV = s.w('فيديو', after=tT); tS = s.w('صوت', after=tT); tR = s.w('بيقرا'); tQ = s.w('ويبعتلها'); tN = s.w('والنتيجة', after=p2)
    it.append(link(280, 600, 280, 700, tT, p3 - 0.1, arrow=True))
    it.append(icon(280, 780, tT, p3 - 0.1, emo='clipboard', size=100, label='قايمة أدواته', ls=28))
    it.append(icon(390, 1060, tV, p3 - 0.1, emo='clapper_board', size=80, label='اعمل فيديو', ls=26))
    it.append(icon(170, 1060, tS, p3 - 0.1, emo='speaker_high_volume', size=80, label='ولّد صوت', ls=26))
    it.append(link(380, 780, 720, 780, tR, p3 - 0.1, arrow=True))
    it.append(icon(820, 780, tR, p3 - 0.1, emo='thought_balloon', size=100, label='بيقرا ويختار', ls=28))
    it.append(link(820, 890, 820, 1000, tQ, p3 - 0.1, arrow=True))
    it.append(icon(820, 1070, tQ, p3 - 0.1, emo='outbox_tray', size=90, label='بيبعت الطلب', ls=26))
    it.append(card(640, 1290, 300, V5 + 'v9__look9_studio.mp4', tN, p3 - 0.1, label='النتيجة ترجعله', ls=26, skip=0))
    # Blender by code: camera / sun / parts
    tC = s.w('الكاميرا', after=p3); tSu = s.w('والشمس', after=p3); tPa = s.w('والقطع', after=p3); tF = s.w('والفيديو', after=p3)
    it.append(card(540, 540, 470, V5 + 'v8__b3d_camera_fly.mp4', tC, tF - 0.1, label='الكاميرا بتطير', ls=26, skip=0))
    it.append(card(540, 870, 470, V5 + 'v8__b3d_sun_set.mp4', tSu, tF - 0.1, label='الشمس بتغرب', ls=26, skip=0))
    it.append(card(540, 1200, 470, V5 + 'clips_v1__clip_201_C11.mp4', tPa, tF - 0.1, label='القطع بتتركب', ls=26, skip=0))
    # this video itself: v2 note 29 the real Claude Code session on top; v2 note 28 the lines run UNDER the Claude box (drawn first)
    it.append(card(540, 620, 600, V5 + 'v8__claude_session_2x.mp4', tF, ar=1280 / 1004, label='جلسة Claude Code الحقيقية', ls=26, skip=0))
    it.append(hub(540, 1110, 'Claude', tF + 0.3, logo=LG('claude.svg'), size=40))
    tools = [('heygen.ico', 'HeyGen', 860, 1000), ('elevenlabs.png', 'ElevenLabs', 220, 1000), ('higgsfield.png', 'Higgsfield', 860, 1260), ('suno.png', 'Suno', 220, 1260)]
    t4 = s.w('بأربع')
    for i, (lg, n, x, y) in enumerate(tools):
        it.append(link(540, 1110, x, y, t4 + 0.15 * i, sw=5, flow=True, dash=True))
        it.append(icon(x, y, t4 + 0.15 * i, logo=LG(lg), size=90, label=n, ls=24))
    return s, it, {'face': face}

# ---------------------------------------------------------------- 09 (v1 notes 22-23; v2 notes 30-33)
@short(9, 'ai_reel_11_steps', 'ريل بنسخة AI منك في 11 خطوة')
def s09():
    s = Short([(1079.899, 1157.802)])
    it = []
    steps = ['واحد', 'اتنين', 'تلاتة', 'أربعة', 'خمسة', 'ستة', 'سبعة', 'تمانية', 'تسعة', 'عشرة', 'حداشر']
    T = []; after = 0
    for wd in steps:
        t = s.w(wd, after=after); T.append(t); after = t + 0.2
    T.append(s.dur)
    it.append(dict(k='steps', at=T[0] - 0.3, x=430, y=420, n=11, size=46, gap=12, cur=[[T[i] - 0.2, i + 1] for i in range(11)]))
    six = [('وش', 'card', V5 + 'v6__face_gen.jpg', 1, 'وش'), ('وصوت', 'icon', 'studio_microphone', None, 'صوت'), ('وستوديو', 'card', V5 + 'studio_look_v2__plate_S4g_empty.png', 16 / 9, 'ستوديو'),
           ('ولقطة', 'card', V5 + 'clips_v1__look_bridge.mp4', 16 / 9, 'لقطة سينمائية'), ('وكابشن', 'icon', 'speech_balloon', None, 'كابشن'), ('ومزيكا', 'icon', 'musical_notes', None, 'مزيكا')]
    it.append(icon(540, 520, s.w('ريل'), T[0] - 0.2, emo='clapper_board', size=70, label='ريل 30 ثانية', ls=26))
    for i, (wd, k, src, ar, lab) in enumerate(six):
        x = 800 - (i % 3) * 260; y = 800 + (i // 3) * 360; t = s.w(wd)
        if k == 'card': it.append(card(x, y, 230 if ar == 1 else 240, src, t, T[0] - 0.2, ar=ar, label=lab, ls=26, skip=0))
        else: it.append(icon(x, y, t, T[0] - 0.2, emo=src, size=120, label=lab, ls=26))
    def o(i): return T[i + 1] - 0.15
    it.append(icon(540, 820, T[0], o(0), logo=LG('claude.svg'), size=170, label='اشترك في Claude'))
    it.append(card(540, 820, 900, V5 + 'pages_v6__claude_new_chat.jpg', T[1], o(1), ar=2.95, label='Claude Desktop ← تبويب Code'))
    for j, (lg, n) in enumerate([('elevenlabs.png', 'ElevenLabs'), ('heygen.ico', 'HeyGen'), ('higgsfield.png', 'Higgsfield'), ('suno.png', 'Suno')]):
        it.append(icon(760 if j % 2 == 0 else 320, 720 + (j // 2) * 330, T[2] + 0.5 + 0.35 * j, o(2), logo=LG(lg), size=120, label=n))
    it.append(card(540, 860, 820, V5 + 'v8__connectors_ui.mp4', T[3], o(3), ar=1020 / 794, label='Settings ← Connectors ← Add custom connector', ls=26, skip=0))
    it.append(card(790, 780, 400, V5 + 'v7__real_room_take_6s.mp4', T[4], o(4), label='كليب قصير ليك', skip=0))
    it.append(link(575, 780, 480, 780, T[4] + 0.6, o(4), arrow=True))
    it.append(card(280, 810, 260, V5 + 'avatar_clips_v2_gen__avatar_012_C02.mp4', T[4] + 0.8, o(4), ar=16 / 9, label='الـ digital twin', skip=0))
    it.append(icon(540, 1170, s.w('موافقة'), o(4), emo='handshake', size=110, label='فيديو موافقة إن ده وشك'))
    it.append(card(540, 820, 700, V5 + 'avatar_clips_v2_gen__avatar_015_C02.mp4', T[5], o(5), label='look جوه الستوديو نفسه', badge='✓', border='#4CD37A', skip=0))
    it.append(stamp(540, 880, T[5] + 1.2, o(5), text='ده كله AI.. صوت وصورة', size=54, rot=-8))   # v2 note 31: the red stamp (+ thud)
    it.append(icon(540, 1250, s.w('الإضاءة'), o(5), emo='light_bulb', size=90, label='الإضاءة واحدة', ls=28))
    it.append(icon(760, 820, T[6] + 0.3, o(6), emo='file_folder', size=150, label='فولدر للمشروع'))
    it.append(icon(320, 820, s.w('CLAUDE.md'), o(6), emo='page_facing_up', size=150, label='CLAUDE.md: قواعدك'))
    for j, (wd, e, lab) in enumerate([('عايز', 'bullseye', 'عايز إيه'), ('وطوله', 'stopwatch', 'طوله'), ('وستايله', 'artist_palette', 'ستايله')]):
        it.append(icon(820 - j * 280, 640, s.w(wd, after=T[7]), o(7), emo=e, size=110, label=lab))
    # v2 note 32: a real prompt typing itself under the 3 icons
    it.append(dict(k='typed', at=s.w('عايز', after=T[7]) + 0.3, out=o(7), x=540, y=880, w=900, dur=4.0, rows=4, size=30,
                   text='اعمل ريل 30 ثانية عن عالم الـ AI: أنا (الـ twin بتاعي) بشرح في الستوديو، لقطة سينمائية لطيارة فوق القاهرة، كابشن عربي كلمة بكلمة، ومزيكا هادية.'))
    chain = [('الصوت', 'elevenlabs.png', 'الصوت'), ('Whisper', 'whisper.png', 'توقيت الكلام'), ('الوش', 'heygen.ico', 'الوش'),
             ('Higgsfield', 'higgsfield.png', 'اللقطة'), ('Suno', 'suno.png', 'المزيكا'), ('Remotion', 'remotion.png', 'Remotion'), ('وffmpeg', 'ffmpeg.ico', 'التجميع')]
    pos = [(830, 620), (540, 620), (250, 620), (250, 950), (540, 950), (830, 950), (540, 1280)]
    prev = None
    for j, (wd, lg, lab) in enumerate(chain):
        t = s.w(wd, after=T[8]); x, y = pos[j]
        if prev: it.append(link(prev[0] + (-80 if prev[0] > x else 80 if prev[0] < x else 0), prev[1] + (0 if prev[1] == y else 110), x + (80 if prev[0] > x else -80 if prev[0] < x else 0), y - (0 if prev[1] == y else 80), t, o(8), arrow=True, sw=5))
        it.append(icon(x, y, t, o(8), logo=LG(lg), size=100, label=lab, ls=26)); prev = (x, y)
    it.append(icon(540, 660, T[9] + 0.2, o(9), emo='magnifying_glass_tilted_left', size=110, label='المراجعة'))
    for j, (wd, e, lab) in enumerate([('الاسم', 'confused_face', 'الاسم اتنطق غلط'), ('والصوت', 'studio_microphone', 'الصوت مش شبهه'), ('والحركة', 'person_running', 'الحركة زيادة')]):
        it.append(icon(820 - j * 280, 980, s.w(wd, after=T[9]), o(9), emo=e, size=100, label=lab, ls=26))
    it.append(icon(540, 1270, s.w('اتصلحت', after=T[9]), o(9), emo='check_mark_button', size=100, label='كله اتصلح'))
    # v2 note 33: a REAL 5-second reel inside a phone: the talking twin in the studio + a cinematic shot + a caption + music (all AI)
    VF = 'projects/aiworld/shorts/v916/'
    it.append(dict(k='phone', at=T[10], x=540, y=930, w=360, label='الريل النهائي (كله AI)', ls=28,
                   shots=[dict(src=V5 + 'avatar_clips_v2_gen__avatar_015_C02.mp4', dur=2.2, skip=0.4, pos='50% 50%'), dict(src=VF + 'look_jet.mp4', dur=1.6, skip=0.3),
                          dict(src=V5 + 'avatar_clips_v2_gen__avatar_015_C02.mp4', dur=1.2, skip=2.8, pos='50% 50%')],
                   caps=[[0, 2.2, 'عالم الـ AI كله'], [2.2, 3.8, 'لقطة متولّدة'], [3.8, 5.0, 'بصوتي ووشي']]))
    ex = {'sfx': [dict(t=round(T[10] + 0.2, 2), f='projects/aiworld/shorts2/reel_music.wav', g=0.35)]}
    face, cov = batch_face(s)
    if face:   # v2 note 30: wider, down to his hands
        face['bz'] = 1.32; face['segs'] = [{**g, 'fy': 0.6} for g in face['segs']]; ex['face'] = face
    return s, it, ex

# ---------------------------------------------------------------- 10 (v1 note 24; v2 notes 34-35)
@short(10, 'gray_boxes_to_cinema', 'مكعبات رمادي ← مشهد سينمائي')
def s10():
    # v2 note 34: the «مواقع التوليد» separator (kids) removed completely, start AND end; note 35: + how we made the boxes: we told Claude, Blender MCP built it
    s = Short([(323.46, 336.35), (864.8, 872.55), (336.95, 338.45)])
    it = []; p2 = s.t(864.8); p3 = s.t(336.95)
    BL = V5 + 'blockouts_v6__bridge_static_blockout.mp4'; LB = V5 + 'clips_v1__look_bridge.mp4'
    tm = s.w('لموديل'); ts = s.w('الشكل', after=tm)
    it.append(icon(420, 400, 0.1, logo=LG('blender.svg'), size=70, label='Blender', ls=24))
    it.append(card(540, 680, 600, BL, 0.5, label='الحركة والكاميرا: مكعبات رمادي', ls=28, skip=0))
    it.append(link(540, 900, 540, 975, tm, arrow=True))
    it.append(icon(540, 1040, tm, logo=LG('higgsfield.png'), size=80, label='موديل فيديو يلبّسها الشكل', ls=28))
    it.append(link(540, 1140, 540, 1180, ts, arrow=True))
    it.append(card(540, 1300, 380, LB, ts, label='نفس الحركة.. شكل جديد', ls=28, skip=0))
    # the boxes themselves: one sentence to Claude -> Blender MCP builds the scene in front of you
    Y = 1300; tc = s.w('Claude', after=p2); tb = s.w('كوبري', after=p2)
    it.append(icon(820, Y + 480, p2 + 0.1, emo='speech_balloon', size=90, label='قلنا لـ Claude', ls=28))
    it.append(link(720, Y + 480, 620, Y + 480, tc, arrow=True))
    it.append(icon(540, Y + 480, tc, logo=LG('claude.svg'), size=90))
    it.append(link(460, Y + 480, 360, Y + 480, tc + 0.5, arrow=True))
    it.append(icon(280, Y + 480, tc + 0.5, logo=LG('blender.svg'), size=90, label='Blender MCP', ls=28))
    it.append(card(540, Y + 860, 820, V5 + 'v10__blender_mcp_build.mp4', tb, label='«اعمل كوبري على النيل».. فيبني المشهد', ls=28, skip=0))
    # «وهتشوف قبل وبعد دلوقتي»: before above, after under it, held 3 s
    Y2 = 2700
    it.append(card(540, Y2 + 620, 640, BL, p3, label='قبل', ls=30, skip=0))
    it.append(link(540, Y2 + 850, 540, Y2 + 920, p3 + 0.6, arrow=True))
    it.append(card(540, Y2 + 1150, 640, LB, p3 + 0.7, label='بعد', ls=30, skip=0, border='#4CD37A'))
    return s, it, {'cam': [[p2, Y], [p3 - 0.2, Y2]], 'hold': 3.0}

# ---------------------------------------------------------------- 11 (v1 notes 25-26; v2 notes 36-38)
@short(11, 'claude_code_motion', 'قلتله حط موشن على الفيديو ده')
def s11():
    # v2 note 38: every cut on whole words (no broken sound); the hook keeps «.. لحد ما الشغل يخلص»
    s = Short([(707.45, 713.40), (687.34, 707.42), (713.42, 730.78), (563.52, 566.22)])   # cut points measured on the voice (gaps at 707.40-707.52 and 713.40)
    it = []; p2 = s.t(s.pieces[1]['a']); p3 = s.t(s.pieces[2]['a']); p4 = s.t(s.pieces[3]['a'])
    face = twin_face(S2 + 'twin_short11v3.mp4', s.dur)        # re-made on the NEW cut (ElevenLabs Sync on his HeyGen twin)
    # hook: v2 note 36 the 4 parts of the loop are there from the start (dark), each lights up on its word and STAYS to the end of the hook
    loop = [('يفهم', 'brain', 540, 540), ('يأمر', 'megaphone', 820, 840), ('يستنى', 'hourglass_not_done', 540, 1140), ('تاني', 'counterclockwise_arrows_button', 260, 840)]
    for j, (wd, e, x, y) in enumerate(loop):
        t = s.w(wd) if j < 3 else s.w('تاني')
        it.append(icon(x, y, 0.1, p2 - 0.1, emo=e, size=110, label={'تاني': 'وتاني..'}.get(wd, wd), sil=t))
    for (x1, y1, x2, y2), t in zip([(640, 620, 760, 740), (760, 940, 640, 1060), (440, 1060, 320, 940), (320, 740, 440, 620)], [s.w('يأمر'), s.w('يستنى'), s.w('يفهم', nth=2), s.w('تاني')]):
        it.append(link(x1, y1, x2, y2, t, p2 - 0.1, arrow=True, sw=6))
    # map 1: folder + video -> Claude Code -> Whisper (words + timing)
    tf = s.w('فولدر'); tv = s.w('فيديو', after=p2); tc = s.w('Claude', after=p2); tw = s.w('Whisper', after=p2)
    it.append(icon(800, 500, tf, emo='file_folder', size=110, label='فولدر فاضي'))
    it.append(card(330, 520, 420, V5 + 'v11__plain_talk.mp4', tv, label='فيديو من غير موشن', ls=26, skip=0))
    it.append(link(800, 620, 620, 740, tc, arrow=True, sw=5)); it.append(link(330, 680, 460, 740, tc, arrow=True, sw=5))
    it.append(hub(540, 810, 'حط موشن على الفيديو ده', tc, logo=LG('claude.svg'), size=32))
    it.append(link(540, 860, 540, 980, tw, arrow=True))
    it.append(card(540, 1140, 520, V5 + 'web__faster_whisper_card.png', tw, ar=2.0, label='Whisper: الكلام + توقيت كل كلمة', ls=28))
    # map 2 (v2 note 37: «يدّي أمر» made clear): Claude orders a code -> waits -> the data comes back -> understands -> orders Remotion
    Y = 1300; th = s.w('ميزة'); ta = s.w('أمر', after=th); tb_ = s.w('البيانات', after=th); twt = s.w('يستنى', after=th); tu = s.w('ويفهمها', after=th)
    tr = s.w('Remotion', after=th)
    it.append(hub(540, Y + 440, 'Claude Code', th, logo=LG('claude.svg'), size=34))
    it.append(link(420, Y + 490, 290, Y + 620, ta, arrow=True, sw=6))
    it.append(icon(250, Y + 700, ta, emo='laptop', size=100, label='1. أمر لكود: شغّل Whisper', ls=26))
    it.append(link(360, Y + 700, 700, Y + 700, tb_, arrow=True, sw=5, flow=True, dash=True))
    it.append(icon(820, Y + 700, tb_, emo='bar_chart', size=100, label='2. البيانات: الكلام + التوقيت', ls=26))
    it.append(icon(540, Y + 640, twt, emo='hourglass_not_done', size=60))
    it.append(link(800, Y + 600, 680, Y + 480, tu, arrow=True, sw=6))
    it.append(icon(900, Y + 440, tu, emo='brain', size=70, label='3. يفهمها', ls=24))
    it.append(link(540, Y + 490, 540, Y + 900, tr, arrow=True, sw=6))
    it.append(icon(540, Y + 980, tr, logo=LG('remotion.png'), size=100, label='4. أمر تاني لـ Remotion', ls=26))
    # map 3: decides the motion per sentence -> folders + code (Remotion) -> transparent motion -> ffmpeg -> the video with motion
    Y2 = 2700; tdec = s.w('بيقرر', after=p3); tfo = s.w('فولدرات', after=p3); ttr = s.w('شفاف', after=p3); tff = s.w('ffmpeg', after=p3); tfin = s.w('بالموشن', after=p3)
    it.append(icon(800, Y2 + 480, tdec, emo='memo', size=100, label='موشن لكل جملة', ls=28))
    it.append(icon(280, Y2 + 480, tfo, emo='file_folder', size=100, label='فولدرات + كود', ls=28))
    it.append(card(540, Y2 + 820, 520, V5 + 'v10__checker_motion.mp4', ttr, label='الموشن شفاف.. من غير خلفية', ls=28, skip=0))
    it.append(icon(800, Y2 + 1170, tff, logo=LG('ffmpeg.ico'), size=90, label='ffmpeg بيركّبه', ls=26))
    it.append(card(360, Y2 + 1210, 420, V5 + 'v11__plain_talk_motion.mp4', tfin, label='الفيديو بالموشن ✓', ls=28, skip=0))
    Y3 = 4200
    it.append(icon(540, Y3 + 760, p4 + 0.1, logo=LG('claude.svg'), size=170, label='الفيديو ده كله من جوه Claude Code'))
    cam = [[th - 0.2, Y], [p3, Y2], [p4, Y3]]
    return s, it, {'face': face, 'cam': cam}

# ---------------------------------------------------------------- 12 (v1 notes 27-28; v2 notes 39-40)
@short(12, 'youtube_ai_label', 'يوتيوب هيكتب على فيديوك إنه AI')
def s12():
    # v2 note 39: starts clean on «يوتيوب» (the sound before it removed); v2 note 40: ends on «ميزة مش عيب», «بموافقته بس» removed (sound + picture)
    s = Short([(1321.85, 1322.3, 'voice'), (1322.3, 1357.78)])   # the first 0.45 s from the voice stem = no sfx under «يوتيوب»
    s.words.insert(0, dict(a=0.1, b=1.2, w='يوتيوب'))   # the word spans the two pieces
    it = []
    TW = S2 + 'twin_short12.mp4'
    tY = s.w('يوتيوب'); tL = s.w('الطويل'); tC = s.w('C2PA'); tM = s.w('وMeta'); tT = s.w('وتيك'); tS = s.w('SynthID'); tD = s.w('وقرارنا')
    it.append(icon(800, 1060, tY, tL - 0.1, logo=LG('youtube.png'), size=110, label='من مايو 2026'))
    it.append(card(360, 1080, 480, 'projects/aiworld/v6/pages/evidence_shots_v1__yt_may2026.png', tY + 0.5, tL - 0.1, ar=1.42, label='label تلقائي', ls=28))
    it.append(card(780, 1080, 420, 'projects/aiworld/v6/pages/evidence_shots_v1__yt_below.png', tL, tC - 0.1, ar=1.42, label='الطويل: تحت المشغل', ls=28))
    it.append(card(300, 1080, 420, 'projects/aiworld/v6/imgs/evidence_shots_v1__yt_overlay.png', s.w('الشورتس'), tC - 0.1, ar=1.42, label='الشورتس: على الفيديو', ls=28))
    it.append(icon(540, 1100, tC, tM - 0.1, logo=LG('c2pa.svg'), size=140, label='C2PA = AI بالكامل'))
    it.append(icon(780, 1100, tM, tS - 0.1, logo=LG('meta.png'), size=120, label='Meta بتقرا العلامة'))
    it.append(icon(300, 1100, tT, tS - 0.1, logo=LG('tiktok.png'), size=120, label='تيك توك بيطلب label'))
    it.append(card(540, 1080, 620, 'projects/aiworld/v6/imgs/evidence_shots_v1__synthid.png', tS, tD - 0.1, ar=1.42, label='SynthID من جوجل', ls=28))
    it.append(stamp(540, 1100, s.w('نعلّم'), size=170, rot=-10))
    return s, it, {'bg': 'face', 'bgVideo': TW, 'bgSkip': round(1321.85 - 1321.78, 3), 'dim': 0.5}

# ---------------------------------------------------------------- 13 (v1 notes 29-30; v2 notes 41-42)
@short(13, 'ai_time_tricks', '4 تريكات AI بتوفرلك يوم')
def s13():
    s = Short([(1160.39, 1185.47), (1189.3, 1198.71)])      # v2 note 41: starts on «شوية تريكات..» (hook removed), «برده» cut
    it = []; p2 = 0.0
    it.append(hub(420, 420, 'تريكات بتوفر وقت', p2, emo='light_bulb', size=34))
    t1 = s.w('واحد', after=p2); t2 = s.w('اتنين', after=p2); t3 = s.w('تلاتة', after=p2); t4 = s.w('أربعة', after=p2)
    y = 580
    it.append(num(990, y, 1, t1))
    for j, (wd, lg, lab) in enumerate([('Scribe', 'elevenlabs.png', 'Scribe'), ('Whisper', 'whisper.png', 'Whisper')]):
        it.append(icon(860 - j * 170, y, s.w(wd, after=t1), logo=LG(lg), size=76, label=lab, ls=24))
    tsrt = s.w('SRT', after=t1)
    it.append(link(605, y, 540, y, tsrt, arrow=True, sw=5))
    it.append(icon(470, y, tsrt, emo='page_facing_up', size=76, label='SRT', ls=24))
    for j, (wd, lg, lab) in enumerate([('CapCut', 'capcut.ico', 'CapCut'), ('Premiere', 'premiere-pro-official.png', 'Premiere')]):
        it.append(icon(310 - j * 170, y, s.w(wd, after=t1), logo=LG(lg), size=76, label=lab, ls=24))
    y = 850
    it.append(num(990, y, 2, t2))
    it.append(icon(860, y, s.w('Remotion', after=t2), logo=LG('remotion.png'), size=76, label='Remotion', ls=24))
    it.append(card(610, y, 260, V5 + 'v10__checker_motion.mp4', s.w('شفافة', after=t2), label='خلفية شفافة', ls=24, skip=0))
    it.append(link(470, y - 20, 420, y - 20, s.w('layer', after=t2), arrow=True, sw=5))
    it.append(card(270, y, 260, V5 + 'clips_v1__clip_026_C02b.mp4', s.w('layer', after=t2), label='layer فوق الفيديو', ls=24, skip=0))
    y = 1110
    it.append(num(990, y, 3, t3))
    it.append(card(740, y, 340, V5 + 'avatar_clips_v2_gen__avatar_015_C02.mp4', s.w('المكان', after=t3), label='الـ look جوه المكان', ls=24, badge='✓', border='#4CD37A', skip=0))
    it.append(icon(330, y - 10, s.w('متركّبش', after=t3), emo='cross_mark', size=80, label='متركّبش الأفاتار على خلفية', ls=24))
    y = 1360
    it.append(num(990, y, 4, t4))
    it.append(icon(780, y, s.w('كلمة', after=t4), emo='confused_face', size=76, label='كلمة بتتنطق غلط', ls=24))
    it.append(link(660, y - 10, 470, y - 10, s.w('غيّر', after=t4), arrow=True, sw=5))
    it.append(icon(340, y, s.w('غيّر', after=t4), emo='pencil', size=76, label='غيّر الجملة نفسها', ls=24))
    ex = {}
    face, cov = batch_face(s)                                 # v2 note 42: bigger + wider circle (FACE_R, bz in batch_face)
    if face: ex['face'] = face
    return s, it, ex
