"""Shorts v2 layouts 08-13 (imported by shorts2_props.py)."""
from shorts2_lib import *
from shorts2_reg import short

# ---------------------------------------------------------------- 08 (notes 19-21)
@short(8, 'mcp_bridge', 'قلت لـ Claude ابني كوبري على النيل')
def s08():
    s = Short([(864.76, 872.69), (836.884, 855.07), (884.67, 898.95)])
    it = []; p2 = s.t(836.884); p3 = s.t(884.67)
    face = twin_face(S2 + 'twin_short08.mp4', s.dur)            # note 21: his generated face in a circle the WHOLE short
    # hook: Blender MCP builds the bridge
    it.append(card(540, 560, 860, V5 + 'v10__blender_mcp_build.mp4', s.w('Blender'), p2 - 0.1, label='Blender MCP', skip=0))
    it.append(card(540, 1120, 640, V5 + 'blockouts_v6__bridge_static_blockout.mp4', s.w('كوبري'), p2 - 0.1, label='كوبري على النيل', skip=0))
    # the map: AI <-> plug <-> any program, then the loop of how it works
    tA = s.w('MCP', after=p2 - 0.2); tP = s.w('برنامج', after=p2)
    it.append(icon(820, 470, tA, p3 - 0.1, logo=LG('claude.svg'), size=110, label='أي AI'))
    it.append(link(710, 470, 620, 470, tA + 0.3, p3 - 0.1, sw=6))
    it.append(icon(540, 470, tA + 0.3, p3 - 0.1, emo='electric_plug', size=110, label='MCP'))
    it.append(link(460, 470, 370, 470, tP, p3 - 0.1, sw=6))
    it.append(icon(260, 470, tP, p3 - 0.1, emo='desktop_computer', size=110, label='أي برنامج'))
    tT = s.w('أدواته'); tV = s.w('فيديو', after=tT); tS = s.w('صوت', after=tT); tR = s.w('بيقرا'); tQ = s.w('ويبعتلها'); tN = s.w('والنتيجة', after=p2)
    it.append(link(260, 590, 260, 700, tT, p3 - 0.1, arrow=True))
    it.append(icon(260, 780, tT, p3 - 0.1, emo='clipboard', size=100, label='قايمة أدواته', ls=28))
    it.append(icon(380, 1060, tV, p3 - 0.1, emo='clapper_board', size=80, label='اعمل فيديو', ls=26))
    it.append(icon(160, 1060, tS, p3 - 0.1, emo='speaker_high_volume', size=80, label='ولّد صوت', ls=26))
    it.append(link(360, 780, 720, 780, tR, p3 - 0.1, arrow=True))
    it.append(icon(820, 780, tR, p3 - 0.1, emo='thought_balloon', size=100, label='بيقرا ويختار', ls=28))
    it.append(link(820, 890, 820, 1000, tQ, p3 - 0.1, arrow=True))
    it.append(icon(820, 1070, tQ, p3 - 0.1, emo='outbox_tray', size=90, label='بيبعت الطلب', ls=26))
    it.append(card(640, 1290, 300, V5 + 'v9__look9_studio.mp4', tN, p3 - 0.1, label='النتيجة ترجعله', ls=26, skip=0))
    # Blender by code: camera / sun / parts
    tC = s.w('الكاميرا', after=p3); tSu = s.w('والشمس', after=p3); tPa = s.w('والقطع', after=p3); tF = s.w('والفيديو', after=p3)
    it.append(card(540, 480, 470, V5 + 'v8__b3d_camera_fly.mp4', tC, tF - 0.1, label='الكاميرا بتطير', ls=26, skip=0))
    it.append(card(540, 820, 470, V5 + 'v8__b3d_sun_set.mp4', tSu, tF - 0.1, label='الشمس بتغرب', ls=26, skip=0))
    it.append(card(540, 1160, 470, V5 + 'clips_v1__clip_201_C11.mp4', tPa, tF - 0.1, label='القطع بتتركب', ls=26, skip=0))
    # this video itself: Claude + 4 tools at once
    it.append(hub(540, 830, 'Claude', tF, logo=LG('claude.svg'), size=40))
    tools = [('heygen.ico', 'HeyGen', 800, 520), ('elevenlabs.png', 'ElevenLabs', 280, 520), ('higgsfield.png', 'Higgsfield', 800, 1140), ('suno.png', 'Suno', 280, 1140)]
    t4 = s.w('بأربع')
    for i, (lg, n, x, y) in enumerate(tools):
        it.append(link(540, 830, x, y + (70 if y < 830 else -80), t4 + 0.15 * i, sw=5, flow=True, dash=True))
        it.append(icon(x, y, t4 + 0.15 * i, logo=LG(lg), size=100, label=n, ls=26))
    return s, it, {'face': face}

# ---------------------------------------------------------------- 09 (notes 22-23)
@short(9, 'ai_reel_11_steps', 'ريل بنسخة AI منك في 11 خطوة')
def s09():
    s = Short([(1079.899, 1157.802)])
    it = []
    steps = ['واحد', 'اتنين', 'تلاتة', 'أربعة', 'خمسة', 'ستة', 'سبعة', 'تمانية', 'تسعة', 'عشرة', 'حداشر']
    T = []; after = 0
    for wd in steps:
        t = s.w(wd, after=after); T.append(t); after = t + 0.2
    T.append(s.dur)
    it.append(dict(k='steps', at=T[0] - 0.3, x=540, y=380, n=11, size=58, gap=18, cur=[[T[i] - 0.2, i + 1] for i in range(11)]))
    # intro: the 6 parts of the reel as pictures/icons with small labels (note 22: show better than text)
    six = [('وش', 'card', V5 + 'v6__face_gen.jpg', 1, 'وش'), ('وصوت', 'icon', 'studio_microphone', None, 'صوت'), ('وستوديو', 'card', V5 + 'studio_look_v2__plate_S4g_empty.png', 16 / 9, 'ستوديو'),
           ('ولقطة', 'card', V5 + 'clips_v1__look_bridge.mp4', 16 / 9, 'لقطة سينمائية'), ('وكابشن', 'icon', 'speech_balloon', None, 'كابشن'), ('ومزيكا', 'icon', 'musical_notes', None, 'مزيكا')]
    it.append(icon(540, 470, s.w('ريل'), T[0] - 0.2, emo='clapper_board', size=70, label='ريل 30 ثانية', ls=26))
    for i, (wd, k, src, ar, lab) in enumerate(six):
        x = 800 - (i % 3) * 260; y = 760 + (i // 3) * 360; t = s.w(wd)
        if k == 'card': it.append(card(x, y, 230 if ar == 1 else 240, src, t, T[0] - 0.2, ar=ar, label=lab, ls=26, skip=0))
        else: it.append(icon(x, y, t, T[0] - 0.2, emo=src, size=120, label=lab, ls=26))
    # one step at a time (the row on top keeps the count); each step = a picture / logos / icons, small label
    def o(i): return T[i + 1] - 0.15
    it.append(icon(540, 820, T[0], o(0), logo=LG('claude.svg'), size=170, label='اشترك في Claude'))
    it.append(card(540, 820, 900, V5 + 'pages_v6__claude_new_chat.jpg', T[1], o(1), ar=2.95, label='Claude Desktop ← تبويب Code'))
    for j, (lg, n) in enumerate([('elevenlabs.png', 'ElevenLabs'), ('heygen.ico', 'HeyGen'), ('higgsfield.png', 'Higgsfield'), ('suno.png', 'Suno')]):
        it.append(icon(760 if j % 2 == 0 else 320, 700 + (j // 2) * 330, T[2] + 0.5 + 0.35 * j, o(2), logo=LG(lg), size=120, label=n))
    it.append(card(540, 830, 820, V5 + 'v8__connectors_ui.mp4', T[3], o(3), ar=1020 / 794, label='Settings ← Connectors ← Add custom connector', ls=26, skip=0))
    it.append(card(790, 760, 400, V5 + 'v7__real_room_take_6s.mp4', T[4], o(4), label='كليب قصير ليك', skip=0))
    it.append(link(575, 760, 480, 760, T[4] + 0.6, o(4), arrow=True))
    it.append(card(280, 790, 260, V5 + 'avatar_clips_v2_gen__avatar_012_C02.mp4', T[4] + 0.8, o(4), ar=16 / 9, label='الـ digital twin', skip=0))
    it.append(icon(540, 1170, s.w('موافقة'), o(4), emo='handshake', size=110, label='فيديو موافقة إن ده وشك'))
    it.append(card(540, 800, 700, V5 + 'avatar_clips_v2_gen__avatar_015_C02.mp4', T[5], o(5), label='look جوه الستوديو نفسه', badge='✓', border='#4CD37A', skip=0))
    it.append(icon(540, 1210, s.w('الإضاءة'), o(5), emo='light_bulb', size=90, label='الإضاءة واحدة', ls=28))
    it.append(icon(760, 800, T[6] + 0.3, o(6), emo='file_folder', size=150, label='فولدر للمشروع'))
    it.append(icon(320, 800, s.w('CLAUDE.md'), o(6), emo='page_facing_up', size=150, label='CLAUDE.md: قواعدك'))
    for j, (wd, e, lab) in enumerate([('عايز', 'bullseye', 'عايز إيه'), ('وطوله', 'stopwatch', 'طوله'), ('وستايله', 'artist_palette', 'ستايله')]):
        it.append(icon(820 - j * 280, 820, s.w(wd, after=T[7]), o(7), emo=e, size=130, label=lab))
    chain = [('الصوت', 'elevenlabs.png', 'الصوت'), ('Whisper', 'whisper.png', 'توقيت الكلام'), ('الوش', 'heygen.ico', 'الوش'),
             ('Higgsfield', 'higgsfield.png', 'اللقطة'), ('Suno', 'suno.png', 'المزيكا'), ('Remotion', 'remotion.png', 'Remotion'), ('وffmpeg', 'ffmpeg.ico', 'التجميع')]
    pos = [(830, 600), (540, 600), (250, 600), (250, 930), (540, 930), (830, 930), (540, 1260)]
    prev = None
    for j, (wd, lg, lab) in enumerate(chain):
        t = s.w(wd, after=T[8]); x, y = pos[j]
        if prev: it.append(link(prev[0] + (-80 if prev[0] > x else 80 if prev[0] < x else 0), prev[1] + (0 if prev[1] == y else 110), x + (80 if prev[0] > x else -80 if prev[0] < x else 0), y - (0 if prev[1] == y else 80), t, o(8), arrow=True, sw=5))
        it.append(icon(x, y, t, o(8), logo=LG(lg), size=100, label=lab, ls=26)); prev = (x, y)
    it.append(icon(540, 640, T[9] + 0.2, o(9), emo='magnifying_glass_tilted_left', size=110, label='المراجعة'))
    for j, (wd, e, lab) in enumerate([('الاسم', 'speaking_head', 'الاسم اتنطق غلط'), ('والصوت', 'studio_microphone', 'الصوت مش شبهه'), ('والحركة', 'person_running', 'الحركة زيادة')]):
        it.append(icon(820 - j * 280, 960, s.w(wd, after=T[9]), o(9), emo=e, size=100, label=lab, ls=26))
    it.append(icon(540, 1260, s.w('اتصلحت', after=T[9]), o(9), emo='check_mark_button', size=100, label='كله اتصلح'))
    it.append(card(540, 900, 380, 'projects/aiworld/shorts/v916/avatar_001_C00.mp4', T[10], ar=9 / 16, label='الريل النهائي', skip=0))
    ex = {}
    face, cov = batch_face(s)
    if face: ex['face'] = face
    return s, it, ex

# ---------------------------------------------------------------- 10 (note 24: ONE mind map)
@short(10, 'gray_boxes_to_cinema', 'مكعبات رمادي ← مشهد سينمائي')
def s10():
    s = Short([(338.9, 341.4), (323.46, 341.4)])
    it = []; p2 = s.t(323.46)
    BL = V5 + 'blockouts_v6__bridge_static_blockout.mp4'; LB = V5 + 'clips_v1__look_bridge.mp4'
    it.append(card(540, 860, 940, LB, 0.0, p2 - 0.1, skip=0))     # hook: the result first
    # the map: Blender (motion + camera) -> a video model dresses it -> the result; before/after stay side by side
    tb = s.w('Blender', after=p2); tm = s.w('لموديل', after=p2); ts = s.w('الشكل', after=p2)
    it.append(icon(540, 390, tb, logo=LG('blender.svg'), size=80))
    it.append(card(540, 630, 600, BL, tb + 0.2, label='الحركة والكاميرا: مكعبات رمادي', ls=28, skip=0))
    it.append(link(540, 860, 540, 935, tm, arrow=True))
    it.append(icon(540, 1000, tm, logo=LG('higgsfield.png'), size=80, label='موديل فيديو يلبّسها الشكل', ls=28))
    it.append(link(540, 1100, 540, 1140, ts, arrow=True))
    it.append(card(540, 1265, 400, LB, ts, label='نفس الحركة.. شكل جديد', ls=28, skip=0))
    return s, it, {}

# ---------------------------------------------------------------- 11 (notes 25-26)
@short(11, 'claude_code_motion', 'قلتله حط موشن على الفيديو ده')
def s11():
    s = Short([(707.26, 711.96), (687.34, 707.76), (713.32, 730.78), (563.52, 566.22)])
    it = []; p2 = s.t(687.34); p3 = s.t(713.32); p4 = s.t(563.52)
    face = twin_face(S2 + 'twin_short11.mp4', s.dur)            # note 26: the face circle stays the whole short
    # hook: the loop understand -> order -> wait -> understand
    loop = [('يفهم', 'brain', 540, 520), ('يأمر', 'megaphone', 820, 820), ('يستنى', 'hourglass_not_done', 540, 1120), ('تاني', 'counterclockwise_arrows_button', 260, 820)]
    for j, (wd, e, x, y) in enumerate(loop):
        t = s.w(wd) if j < 3 else s.w('تاني')
        it.append(icon(x, y, t, p2 - 0.1, emo=e, size=110, label={'تاني': 'وتاني..'}.get(wd, wd)))
    for (x1, y1, x2, y2), t in zip([(640, 600, 760, 720), (760, 920, 640, 1040), (440, 1040, 320, 920), (320, 720, 440, 600)], [s.w('يأمر'), s.w('يستنى'), s.w('يفهم', nth=2), s.w('تاني')]):
        it.append(link(x1, y1, x2, y2, t, p2 - 0.1, arrow=True, sw=6))
    # map 1: folder + video -> Claude Code -> Whisper (words + timing)
    tf = s.w('فولدر'); tv = s.w('فيديو', after=p2); tc = s.w('Claude', after=p2); tw = s.w('Whisper', after=p2)
    it.append(icon(800, 470, tf, emo='file_folder', size=110, label='فولدر فاضي'))
    it.append(card(330, 500, 420, V5 + 'v11__plain_talk.mp4', tv, label='فيديو من غير موشن', ls=26, skip=0))
    it.append(link(800, 590, 620, 720, tc, arrow=True, sw=5)); it.append(link(330, 660, 460, 720, tc, arrow=True, sw=5))
    it.append(hub(540, 790, 'حط موشن على الفيديو ده', tc, logo=LG('claude.svg'), size=32))
    it.append(link(540, 840, 540, 960, tw, arrow=True))
    it.append(card(540, 1120, 520, V5 + 'web__faster_whisper_card.png', tw, ar=2.0, label='Whisper: الكلام + توقيت كل كلمة', ls=28))
    # map 2 (camera down): the AI gives an order, waits, understands, orders again -> Remotion
    Y = 1300; th = s.w('ميزة')
    it.append(hub(540, Y + 380, 'ميزة الـ AI', th, emo='sparkles', size=34))
    it.append(icon(820, Y + 640, s.w('أمر', after=th), emo='megaphone', size=100, label='أمر لكود', ls=28))
    it.append(link(710, Y + 640, 650, Y + 640, s.w('يستنى', after=th), arrow=True))
    it.append(icon(540, Y + 640, s.w('يستنى', after=th), emo='hourglass_not_done', size=100, label='يستنى', ls=28))
    it.append(link(430, Y + 640, 370, Y + 640, s.w('ويفهمها', after=th), arrow=True))
    it.append(icon(260, Y + 640, s.w('ويفهمها', after=th), emo='brain', size=100, label='يفهم النتيجة', ls=28))
    it.append(link(260, Y + 760, 460, Y + 900, s.w('Remotion', after=th), arrow=True))
    it.append(icon(540, Y + 960, s.w('Remotion', after=th), logo=LG('remotion.png'), size=100, label='أمر تاني لـ Remotion', ls=28))
    # map 3: decides the motion per sentence -> folders + code (Remotion) -> transparent motion -> ffmpeg -> the video with motion
    Y2 = 2700; tdec = s.w('بيقرر', after=p3); tfo = s.w('فولدرات', after=p3); ttr = s.w('شفاف', after=p3); tff = s.w('ffmpeg', after=p3); tfin = s.w('بالموشن', after=p3)
    it.append(icon(800, Y2 + 450, tdec, emo='memo', size=100, label='موشن لكل جملة', ls=28))
    it.append(icon(280, Y2 + 450, tfo, emo='file_folder', size=100, label='فولدرات + كود', ls=28))
    it.append(card(540, Y2 + 800, 520, V5 + 'v10__checker_motion.mp4', ttr, label='الموشن شفاف.. من غير خلفية', ls=28, skip=0))
    it.append(icon(800, Y2 + 1160, tff, logo=LG('ffmpeg.ico'), size=90, label='ffmpeg بيركّبه', ls=26))
    it.append(card(360, Y2 + 1200, 420, V5 + 'v11__plain_talk_motion.mp4', tfin, label='الفيديو بالموشن ✓', ls=28, skip=0))
    Y3 = 4200
    it.append(icon(540, Y3 + 760, p4 + 0.1, logo=LG('claude.svg'), size=170, label='الفيديو ده كله من جوه Claude Code'))
    cam = [[th - 0.2, Y], [p3, Y2], [p4, Y3]]
    return s, it, {'face': face, 'cam': cam}

# ---------------------------------------------------------------- 12 (notes 27-28: him full frame under a dark layer the whole short)
@short(12, 'youtube_ai_label', 'يوتيوب هيكتب على فيديوك إنه AI')
def s12():
    s = Short([(1321.78, 1361.04)])
    it = []
    TW = S2 + 'twin_short12.mp4'
    tY = s.w('يوتيوب'); tL = s.w('الطويل'); tC = s.w('C2PA'); tM = s.w('وMeta'); tT = s.w('وتيك'); tS = s.w('SynthID'); tD = s.w('وقرارنا'); tO = s.w('وأي')
    it.append(icon(800, 1060, tY, tL - 0.1, logo=LG('youtube.png'), size=110, label='من مايو 2026'))
    it.append(card(360, 1080, 480, 'projects/aiworld/v6/pages/evidence_shots_v1__yt_may2026.png', tY + 0.5, tL - 0.1, ar=1.42, label='label تلقائي', ls=28))
    it.append(card(780, 1080, 420, 'projects/aiworld/v6/pages/evidence_shots_v1__yt_below.png', tL, tC - 0.1, ar=1.42, label='الطويل: تحت المشغل', ls=28))
    it.append(card(300, 1080, 420, 'projects/aiworld/v6/imgs/evidence_shots_v1__yt_overlay.png', s.w('الشورتس'), tC - 0.1, ar=1.42, label='الشورتس: على الفيديو', ls=28))
    it.append(icon(540, 1100, tC, tM - 0.1, logo=LG('c2pa.svg'), size=140, label='C2PA = AI بالكامل'))
    it.append(icon(780, 1100, tM, tS - 0.1, logo=LG('meta.png'), size=120, label='Meta بتقرا العلامة'))
    it.append(icon(300, 1100, tT, tS - 0.1, logo=LG('tiktok.png'), size=120, label='تيك توك بيطلب label'))
    it.append(card(540, 1080, 620, 'projects/aiworld/v6/imgs/evidence_shots_v1__synthid.png', tS, tD - 0.1, ar=1.42, label='SynthID من جوجل', ls=28))
    it.append(stamp(540, 1100, s.w('نعلّم'), tO - 0.1, size=170, rot=-10))
    it.append(icon(540, 1110, tO, emo='handshake', size=150, label='وش أو صوت حقيقي.. بموافقته بس'))
    return s, it, {'bg': 'face', 'bgVideo': TW, 'dim': 0.5}

# ---------------------------------------------------------------- 13 (notes 29-30)
@short(13, 'ai_time_tricks', '4 تريكات AI بتوفرلك يوم')
def s13():
    s = Short([(1198.75, 1203.77), (1160.39, 1185.47), (1189.267, 1198.71)])
    it = []; p2 = s.t(1160.39)
    # hook = trick 5: the last frame of a shot is the first frame of the next
    it.append(card(780, 760, 400, V5 + 'v6__frame_end.jpg', s.w('آخر'), p2 - 0.1, label='آخر فريم', ls=28))
    it.append(link(570, 760, 490, 760, s.w('أول'), p2 - 0.1, arrow=True))
    it.append(card(280, 760, 400, V5 + 'v6__frame_end.jpg', s.w('أول'), p2 - 0.1, label='أول فريم في اللي بعده', ls=28))
    it.append(icon(540, 1120, s.w('transition'), p2 - 0.1, emo='sparkles', size=100, label='transition ناعم'))
    # the map: 4 numbered rows that stay
    it.append(hub(540, 380, 'تريكات بتوفر وقت', p2, emo='light_bulb', size=34))
    t1 = s.w('واحد', after=p2); t2 = s.w('اتنين', after=p2); t3 = s.w('تلاتة', after=p2); t4 = s.w('أربعة', after=p2)
    y = 560
    it.append(num(990, y, 1, t1))
    for j, (wd, lg, lab) in enumerate([('Scribe', 'elevenlabs.png', 'Scribe'), ('Whisper', 'whisper.png', 'Whisper')]):
        it.append(icon(860 - j * 170, y, s.w(wd, after=t1), logo=LG(lg), size=76, label=lab, ls=24))
    tsrt = s.w('SRT', after=t1)
    it.append(link(605, y, 540, y, tsrt, arrow=True, sw=5))
    it.append(icon(470, y, tsrt, emo='page_facing_up', size=76, label='SRT', ls=24))
    for j, (wd, lg, lab) in enumerate([('CapCut', 'capcut.ico', 'CapCut'), ('Premiere', 'premiere-pro-official.png', 'Premiere')]):
        it.append(icon(310 - j * 170, y, s.w(wd, after=t1), logo=LG(lg), size=76, label=lab, ls=24))
    y = 830
    it.append(num(990, y, 2, t2))
    it.append(icon(860, y, s.w('Remotion', after=t2), logo=LG('remotion.png'), size=76, label='Remotion', ls=24))
    it.append(card(610, y, 260, V5 + 'v10__checker_motion.mp4', s.w('شفافة', after=t2), label='خلفية شفافة', ls=24, skip=0))
    it.append(link(470, y - 20, 420, y - 20, s.w('layer', after=t2), arrow=True, sw=5))
    it.append(card(270, y, 260, V5 + 'clips_v1__clip_026_C02b.mp4', s.w('layer', after=t2), label='layer فوق الفيديو', ls=24, skip=0))
    y = 1100
    it.append(num(990, y, 3, t3))
    it.append(card(740, y, 340, V5 + 'avatar_clips_v2_gen__avatar_015_C02.mp4', s.w('المكان', after=t3), label='الـ look جوه المكان', ls=24, badge='✓', border='#4CD37A', skip=0))
    it.append(icon(330, y - 10, s.w('متركّبش', after=t3), emo='cross_mark', size=80, label='متركّبش الأفاتار على خلفية', ls=24))
    y = 1350
    it.append(num(990, y, 4, t4))
    it.append(icon(780, y, s.w('كلمة', after=t4), emo='speaking_head', size=76, label='كلمة بتتنطق غلط', ls=24))
    it.append(link(660, y - 10, 470, y - 10, s.w('غيّر', after=t4), arrow=True, sw=5))
    it.append(icon(340, y, s.w('غيّر', after=t4), emo='pencil', size=76, label='غيّر الجملة نفسها', ls=24))
    ex = {}
    face, cov = batch_face(s)
    if face: ex['face'] = face
    return s, it, ex
