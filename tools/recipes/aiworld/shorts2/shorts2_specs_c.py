"""Shorts 15-24 (v2 = new shorts from the parts no short covered; v3 = Aly's v2 review notes 43-65 in review_shorts_v2_notes.md).
Same rules: little text, pictures/icons with small labels, maps that grow, his talking twin (circle or full frame), CTA at the end."""
from shorts2_lib import *
from shorts2_reg import short

def end_video(it, s, t, Y, thumb, qr, label):
    """a video on the channel: its thumbnail WITH its QR (rule: never a YouTube QR without the thumbnail)"""
    it.append(card(540, Y + 700, 820, thumb, t, label=label))
    it.append(card(540, Y + 1190, 240, qr, t + 0.4, ar=1, label='امسح الكود', ls=26, bw=8))

def bg_face(n):
    """v2 notes 55/57/59/62/63: his talking twin FULL frame under a dark layer the whole short; nothing on his face (BGFACE_BOX)"""
    return {'bg': 'face', 'bgVideo': S2 + f'twin_short{n}.mp4', 'dim': 0.5}

# ---------------------------------------------------------------- 15 images (v2 note 43: the wide talking circle the whole short)
@short(15, 'ai_images', 'الصور بالـ AI: نوعين.. ومشكلة واحدة')
def s15():
    s = Short([snap(109.0, 148.6)])
    it = [hub(420, 420, 'الصور', 0.05, emo='framed_picture', size=36)]
    tk = s.w('كلام'); tp = s.w('وصورة')
    it.append(icon(820, 620, tk, emo='memo', size=100, label='وصف مكتوب', ls=28))
    it.append(link(700, 620, 540, 620, tk + 0.4, arrow=True))
    it.append(card(330, 620, 380, 'projects/aiworld/v6/imgs/keyframes_final__kf_019_C02a.png', tk + 0.6, label='صورة', ls=28))
    it.append(card(820, 920, 300, 'projects/aiworld/v6/imgs/keyframes_final__kf_019_C02a.png', tp, label='صورة', ls=28))
    it.append(link(660, 920, 540, 920, s.w('عدّل'), arrow=True))
    it.append(card(330, 920, 380, 'projects/aiworld/v6/imgs/keyframes_final__kf_019_C02a_EDIT_red_noBeard.png', s.w('عدّل'), label='عدّلها', ls=28))
    for i, (wd, e, lab) in enumerate([('غيّر', 'scissors', 'الخلفية'), ('امسح', 'sponge', 'امسح حاجة'), ('كمّل', 'left-right_arrow', 'برا الكادر'), ('بستايل', 'artist_palette', 'ستايل تاني')]):
        it.append(icon(860 - i * 220, 1230, s.w(wd), emo=e, size=80, label=lab, ls=24))
    Y = 1300; tm = s.w('أمثلة'); tpr = s.w('مشكلة'); tso = s.w('حلول')
    for i, (wd, lg, lab) in enumerate([('Nano', 'gemini.png', 'Nano Banana'), ('وGPT', 'openai.png', 'GPT Image'), ('وSeedream', 'seedance.ico', 'Seedream'), ('Higgsfield', 'higgsfield.png', 'Higgsfield')]):
        it.append(icon(860 - i * 220, Y + 470, s.w(wd, after=tm), logo=LG(lg), size=80, label=lab, ls=24))
    it.append(card(540, Y + 780, 760, V5 + 'output__keyframes_v2_test_compare.jpg', tpr, label='المشكلة: الشخصية تفضل هي هي', ls=28))
    for i, (wd, f, lab) in enumerate([('Soul', 'pages_v5__hf_character_crop.png', 'Soul ID'), ('مرجع', 'v6__refs_plus_sheet.jpg', 'صور مرجع'), ('LoRA', 'pages_v5__hf_lora_crop.png', 'LoRA على وشك')]):
        it.append(card(820 - i * 280, Y + 1160, 250, V5 + f, s.w(wd, after=tso), label=lab, ls=24))
    Y2 = 2700; tt = s.w('أدوات', after=tso)
    for i, (wd, f, lab) in enumerate([('تكبير', 'v5__demo_upscale.jpg', 'تكبير من غير ما تبوظ'), ('وشيل', 'v5__demo_bg_remove.jpg', 'شيل الخلفية'),
                                      ('ولوجوهات', 'v5__demo_logos.jpg', 'لوجوهات وفيكتور'), ('وثمبنيلز', 'v5__demo_thumbs.jpg', 'ثمبنيلز')]):
        it.append(card(780 if i % 2 == 0 else 300, Y2 + 580 + (i // 2) * 360, 420, V5 + f, s.w(wd, after=tt), label=lab, ls=26))
    return s, it, {'cam': [[tm - 0.2, Y], [tt - 0.2, Y2]], 'face': twin_face(S2 + 'twin_short15.mp4', s.dur)}

# ---------------------------------------------------------------- 16 video (v2 notes 44-49)
def v2v_map(it, Y, tv, tst, tch, tpl, out=None):
    """v2 note 45: the video-to-video example on its own screen as a map, the videos BIG: the original on top, 3 branches under it"""
    it.append(card(540, Y + 590, 600, V5 + 'clips_v1__clip_026_C02b.mp4', tv, out, label='الأصلي', ls=28, skip=0, border='#E9B949'))
    for (x, y, t, f, lab) in [(790, Y + 1000, tst, 'clips_v1__clip_028_C02b.mp4', 'ستايل تاني'), (290, Y + 1000, tch, 'v9__v2v_character.mp4', 'شخصية تانية'),
                              (540, Y + 1300, tpl, 'v9__v2v_place.mp4', 'مكان تاني')]:
        it.append(link(540, Y + 770, x, y - 120, t, out, sw=5, arrow=True))
        it.append(card(x, y, 420 if y < Y + 1200 else 380, V5 + f, t, out, label=lab, ls=26, skip=0))

@short(16, 'ai_video_family', 'الفيديو بالـ AI: العيلة كلها في دقيقة')
def s16():
    # note 46: the hook = that example first; note 44: the 1.9 s pause after «تبقى فيديو» cut (the other pauses stay); note 48: ends after «.. فيلم قصير اتعمل بالـ AI» whole
    s = Short([(177.97, 185.42), (151.25, 156.1), (158.08, 204.25)])
    it = []; p2 = s.t(151.25)
    v2v_map(it, 0, s.w('video'), s.w('الستايل'), s.w('شخصية'), s.w('المكان'), p2 - 0.1)
    it.append(hub(420, 420, 'الفيديو', p2, emo='clapper_board', size=36))
    tk = s.w('كلام', after=p2); tp = s.w('وصورة', after=p2); tf = s.w('frame', after=p2)
    it.append(icon(820, 620, tk, emo='memo', size=100, label='وصف', ls=28))
    it.append(link(700, 620, 540, 620, tk + 0.4, arrow=True))
    it.append(card(330, 620, 380, V5 + 'clips_v1__clip_029_C02b.mp4', tk + 0.6, label='فيديو', ls=28, skip=0))
    it.append(card(820, 920, 300, V5 + 'keyframes_final__kf_026_C02b.png', tp, label='صورة', ls=28))
    it.append(link(660, 920, 540, 920, tp + 0.4, arrow=True))
    it.append(card(330, 920, 380, V5 + 'clips_v1__clip_026_C02b.mp4', tp + 0.6, label='بقت فيديو', ls=28, skip=0))
    it.append(card(840, 1230, 240, V5 + 'v8__f032_first.jpg', s.w('أول', after=tf), label='أول صورة', ls=24))
    it.append(card(540, 1230, 240, V5 + 'v8__f032_last.jpg', s.w('وآخر', after=tf), label='آخر صورة', ls=24))
    it.append(card(240, 1230, 240, V5 + 'clips_v1__clip_032_C02b.mp4', s.w('النص', after=tf), label='اللي في النص', ls=24, skip=0))
    Y = 1300; tc = s.w('حركة', after=p2); tmo = s.w('الموديلات', after=p2)
    for i, (wd, f, lab) in enumerate([('dolly', 'clips_v1__clip_006_C01.mp4', 'dolly'), ('orbit', 'clips_v1__clip_204_C11.mp4', 'orbit'), ('crane', 'clips_v1__clip_029_C02b.mp4', 'crane')]):
        it.append(card(830 - i * 290, Y + 520, 270, V5 + f, s.w(wd, after=p2), label=lab, ls=26, skip=0))
    for i, (wd, lg, lab) in enumerate([('Seedance', 'seedance.ico', 'Seedance'), ('وKling', 'kling.png', 'Kling'), ('وVeo', 'veo.ico', 'Veo'), ('وWan', 'wan.ico', 'Wan'), ('وMiniMax', 'minimax.ico', 'MiniMax')]):
        it.append(icon(880 - i * 170, Y + 860, s.w(wd, after=tmo), logo=LG(lg), size=76, label=lab, ls=22))
    Yv = 2600; tv = s.w('video', after=p2)
    v2v_map(it, Yv, tv, s.w('الستايل', after=tv), s.w('شخصية', after=tv), s.w('المكان', after=tv))
    # Genjutsu: the official clip + note 47: HIS reel made with Genjutsu beside it
    Y2 = 4000; tg = s.w('Genjutsu', after=p2); te = s.w('تطويل', after=p2)
    it.append(card(330, Y2 + 700, 420, V5 + 'v10__genjutsu_official.mp4', tg, label='Genjutsu: الحركة تتنقل لشخصيتك', ls=26, skip=0))
    it.append(card(820, Y2 + 700, 300, V5 + 'v8__genjutsu_reel.mp4', tg + 0.5, ar=9 / 16, label='الريل بتاعي بـ Genjutsu', ls=26, skip=0))
    for i, (wd, e, lab) in enumerate([('تطويل', 'play_button', 'تطويل'), ('وتكبيره', 'magnifying_glass_tilted_left', 'تكبير 4K'), ('الفريمات', 'film_frames', 'فريمات أكتر = ناعم')]):
        it.append(icon(820 - i * 280, Y2 + 1150, s.w(wd, after=te - 0.1), emo=e, size=100, label=lab, ls=26))
    # note 48: BOTH videos on the channel: Genjutsu + the short film, each with its QR
    Y3 = 5400; tq = s.w('وعندي', after=p2); tfi = s.w('وفيلم', after=tq)
    it.append(card(600, Y3 + 600, 620, V5 + 'channel__thumb_8d4jkySoXe4.jpg', tq, label='فيديو Genjutsu', ls=26))
    it.append(card(480, Y3 + 1060, 620, V5 + 'channel__thumb_PJTcdeSiDUI.jpg', tfi, label='الفيلم القصير اللي اتعمل بالـ AI', ls=26))
    it.append(card(150, Y3 + 650, 150, V5 + 'channel__qr_8d4jkySoXe4.png', tq + 0.4, ar=1, bw=5))
    it.append(card(930, Y3 + 1100, 150, V5 + 'channel__qr_PJTcdeSiDUI.png', tfi + 0.4, ar=1, bw=5))
    cam = [[tc - 0.2, Y], [tv - 0.2, Yv], [tg - 0.2, Y2], [tq - 0.2, Y3]]
    face = twin_face(S2 + 'twin_short16.mp4', s.dur)
    face['segs'].append(dict(img=S2 + 'twin_short16_last.png', **{'from': s.dur}, dur=3.0, skip=0))   # the 3 s hold: his last frame (the circle never empties)
    return s, it, {'cam': cam, 'hold': 3.0, 'face': face}

# ---------------------------------------------------------------- 17 voice + music (v2 notes 50-53)
@short(17, 'ai_voice_music', 'الصوت والمزيكا بالـ AI')
def s17():
    # note 51: starts on «الصوت» (was cut); note 53: «كسب» whole, then the kids «Suno», then «بيعمل أغنية..» (no clash)
    s = Short([(252.1, 284.85), (284.97, 286.25), (288.18, 299.58)])
    if not s.words or s.words[0]['w'] != 'الصوت': s.words.insert(0, dict(a=0.12, b=0.62, w='الصوت'))   # its word time (251.5) is early
    it = [hub(540, 380, 'الصوت', 0.05, emo='studio_microphone', size=36)]
    br = [('text', 'speaker_high_volume', 'تكتب.. وهو يقرا', 820, 620), ('clone', 'studio_microphone', 'نسخة من صوتك', 260, 620),
          ('changer', 'shuffle_tracks_button', 'صوتك يتحول لصوت تاني', 820, 900), ('design', 'artist_palette', 'صوت جديد من وصف', 260, 900),
          ('مؤثرات', 'collision', 'مؤثرات من وصف', 820, 1180), ('وتنضيف', 'broom', 'تنضيف من الدوشة', 540, 1180), ('وفصل', 'scissors', 'فصل الصوت عن المزيكا', 260, 1180)]
    for wd, e, lab, x, y in br:   # note 52: the lines start UNDER the box (drawn behind it)
        t = s.w(wd); it.append(link(540, 410, x, y - 60, t, op=0.5, sw=4)); it.append(icon(x, y, t, emo=e, size=90, label=lab, ls=26))
    Y = 1300; th = s.w('والصراحة'); tw = s.w('والصوت', after=th)
    it.append(icon(540, Y + 520, th, emo='warning', size=110, label='النسخ السريعة لسه بتبان AI'))
    it.append(icon(540, Y + 820, tw, emo='trophy', size=110, label='الصوت اللي بتسمعه ده كسب'))
    it.append(wave(540, Y + 1060, tw + 0.3, w=560, h=110))
    Y2 = 2600; pk = s.t(284.97); p2 = s.t(288.18)
    it.append(icon(540, Y2 + 450, pk, logo=LG('suno.png'), size=110, label='Suno: أغنية كاملة'))
    it.append(icon(800, Y2 + 740, s.w('الكلمات', after=p2), emo='memo', size=90, label='الكلمات', ls=26))
    it.append(icon(280, Y2 + 740, s.w('الستايل', after=p2), emo='artist_palette', size=90, label='الستايل', ls=26))
    tg = s.w('أغنية', after=p2 + 1)
    it.append(link(760, Y2 + 850, 620, Y2 + 920, tg, arrow=True)); it.append(link(320, Y2 + 850, 460, Y2 + 920, tg, arrow=True))
    it.append(icon(540, Y2 + 980, tg, emo='musical_notes', size=110, label='أغنية بصوت ومزيكا'))
    it.append(icon(540, Y2 + 1260, s.w('تعدل', after=p2), emo='pencil', size=90, label='v6: عدّل جزء بالكلام.. «خلّي الكورس كورال»', ls=26))
    # note 50: his talking twin the whole short (made on this cut; quiet while the kids shout)
    return s, it, {'cam': [[th - 0.2, Y], [pk - 0.1, Y2]], 'face': twin_face(S2 + 'twin_short17.mp4', s.dur)}

# ---------------------------------------------------------------- 18 LLM vs agent (v2 note 54)
@short(18, 'llm_vs_agent', 'يعني إيه LLM؟ ويعني إيه agent؟')
def s18():
    s = Short([snap(526.6, 563.3)])
    it = []
    tl = s.w('LLM'); ta = s.w('agent')
    it.append(icon(800, 480, tl, emo='brain', size=120, label='LLM: اتدرب على كلام كتير'))
    it.append(icon(280, 480, ta, emo='robot', size=120, label='agent = LLM ليه إيدين'))
    it.append(link(660, 480, 420, 480, ta, arrow=True))
    for i, (wd, e, lab) in enumerate([('بيفتح', 'open_file_folder', 'يفتح ملفات'), ('ويشغّل', 'gear', 'يشغّل برامج'), ('ويشوف', 'magnifying_glass_tilted_left', 'يشوف ويصلّح')]):
        x = 820 - i * 280; it.append(link(280, 610, x, 750, s.w(wd), op=0.5, sw=4)); it.append(icon(x, 830, s.w(wd), emo=e, size=90, label=lab, ls=26))
    tb = s.w('بتكلّمه')
    it.append(icon(800, 1130, tb, emo='speech_balloon', size=100, label='بتكلّمه وتفكّروا سوا', ls=26))
    it.append(link(690, 1130, 420, 1130, s.w('يشتغل'), arrow=True))
    it.append(icon(300, 1130, s.w('يشتغل'), emo='robot', size=100, label='وهو اللي يشتغل', ls=26))
    tg = s.w('التوليد')
    for i, lg in enumerate(['elevenlabs.png', 'higgsfield.png', 'heygen.ico', 'suno.png']):
        it.append(icon(750 - i * 140, 1370, tg + 0.15 * i, logo=LG(lg), size=64))
    Y = 1300; tc = s.w('مبقاش')
    it.append(card(540, Y + 540, 760, V5 + 'pages_v6__claude_new_chat.jpg', s.w('الشات', after=tc), ar=2.95, label='الشات: كلام وتفكير', ls=28))
    it.append(card(780, Y + 910, 400, V5 + 'v10__cowork_official.mp4', s.w('وCowork'), label='Cowork: ملفاتك وبرامجك', ls=26, skip=0))
    it.append(icon(280, Y + 890, s.w('وCode'), logo=LG('claude.svg'), size=110, label='Code: بيكتب كود', ls=26))
    it.append(icon(540, Y + 1240, s.w('يخلّص'), emo='check_mark_button', size=90, label='الكود علشان يخلّص شغلك إنت', ls=26))
    return s, it, {'cam': [[tc - 0.2, Y]], 'face': twin_face(S2 + 'twin_short18.mp4', s.dur)}

# ---------------------------------------------------------------- 19 free on your PC (v2 note 55: him full frame + dark layer, nothing on his face)
@short(19, 'free_on_your_pc', 'فيديوهات AI ببلاش على جهازك')
def s19():
    s = Short([snap(499.7, 522.0)])
    it = []
    it.append(icon(190, 470, 0.1, logo=LG('comfyui.png'), size=110, label='ComfyUI على جهازك', ls=26))
    it.append(icon(890, 470, s.w('nodes'), emo='link', size=90, label='nodes + templates', ls=26))
    for i, (wd, lg, lab) in enumerate([('LTX', 'ltx.png', 'LTX 2.5: 4K + صوت'), ('وWan', 'wan.ico', 'Wan'), ('وFlux', 'flux.png', 'Flux: صور'), ('وQwen', 'qwen.png', 'Qwen')]):
        it.append(icon(820 - i * 190, 900, s.w(wd), logo=LG(lg), size=90, label=lab, ls=22))
    it.append(icon(540, 1130, s.w('ضعيف'), emo='cloud', size=90, label='جهازك ضعيف؟ Comfy Cloud', ls=26))
    tt = s.w('تعرفها')
    for i, (wd, lg, lab) in enumerate([('Firefly', 'firefly.png', 'Firefly'), ('وRunway', 'runway.png', 'Runway'), ('وLuma', 'luma-card.png', 'Luma'), ('وCapCut', 'capcut.ico', 'CapCut')]):
        it.append(icon(810 - i * 180, 1350, s.w(wd, after=tt - 0.2), logo=LG(lg), size=64, label=lab, ls=20))
    return s, it, bg_face(19)

# ---------------------------------------------------------------- 20 Codex + the Chinese models (v2 notes 56-58)
FAMS = [('artist_palette', 'التوليد'), ('brain', 'LLMs و agents'), ('scroll', 'السكريبتات'), ('electric_plug', 'الـ MCP'), ('notebook', 'الـ skills'), ('person_raising_hand', 'الإنسان')]
def tree(it, at, out, lit, child):
    """v2 note 58: the WHOLE tree of the long video while the kids shout, the family we are in lit + its branch named"""
    it.append(hub(540, 860, 'عالم الـ AI', at, out, emo='globe_with_meridians', size=32))
    for i, (e, lab) in enumerate(FAMS):
        x = 830 - (i % 3) * 290; y = 1060 + (i // 3) * 230
        it.append(link(540, 900, x, y - 60, at + 0.1, out, op=0.5, sw=4))
        it.append(icon(x, y, at + 0.1 + 0.05 * i, out, emo=e, size=80, label=lab + (f' ← {child}' if i == lit else ''), ls=24, dim=i != lit, lc='#E9B949' if i == lit else None))

@short(20, 'codex_and_china', 'مش Claude بس: Codex والموديلات الصيني')
def s20():
    # note 56: no 3-second wait at the start: the kids' «Codex» then straight to him (the cheer cut); the middle kids shout kept (pauses elsewhere stay)
    s = Short([(736.42, 737.35), (739.1, 755.3), (756.65, 778.42)])
    s.words = [w for w in s.words if w['w'] not in ('بمتين.', 'وتصحيح', 'Codex') or w['a'] > 1.0]
    it = []; p2 = s.t(739.1); p3 = s.t(756.65); pv = p3 + 3.15
    tree(it, 0.0, p2 + 1.6, 1, 'Codex')
    ta = s.w('تطبيق', after=p2)
    it.append(icon(190, 470, p2 + 0.1, logo=LG('openai-codex.png'), size=100, label='Codex من OpenAI', ls=26))
    it.append(card(540, 1010, 640, V5 + 'pages_v5__codex_app.png', ta, p3 - 0.1, label='تطبيق Desktop زي Claude', ls=28))
    it.append(icon(890, 470, s.w('skills', after=p2), p3 - 0.1, emo='notebook', size=80, label='skills بنفس المعيار', ls=24))
    it.append(icon(190, 680, s.w('Ollama', after=p2), p3 - 0.1, logo=LG('ollama.png'), size=80, label='Ollama', ls=24))
    it.append(icon(890, 680, s.w('LM', after=p2), p3 - 0.1, logo=LG('lmstudio.ico'), size=80, label='LM Studio', ls=24))
    it.append(icon(700, 1330, s.w('Cursor', after=p2), p3 - 0.1, logo=LG('cursor.png'), size=80, label='Cursor', ls=24))
    it.append(icon(380, 1330, s.w('وAntigravity', after=p2) if any('Antigravity' in w['w'] for w in s.words) else s.w('Cursor', after=p2) + 0.4, p3 - 0.1,
                   logo=LG('antigravity.png'), size=80, label='Antigravity', ls=24))
    tree(it, p3, pv, 1, 'الموديلات الصيني')
    ch = [('Kimi', 'kimi.ico', 'Kimi K3.1'), ('وDeepSeek', 'deepseek.ico', 'DeepSeek V4.1'), ('وQwen', 'qwen.png', 'Qwen'),
          ('وGLM', 'glm.png', 'GLM'), ('وMiniMax', 'minimax.ico', 'MiniMax M3: كلام'), ('H3', 'minimax.ico', 'MiniMax H3: فيديو')]
    tv = s.w('وكتير', after=pv)
    for i, (wd, lg, lab) in enumerate(ch):
        it.append(icon(820 - (i % 3) * 280, 900 + (i // 3) * 250, s.w(wd, after=pv), tv - 0.1, logo=LG(lg), size=86, label=lab, ls=24))
    for i, (wd, lg, lab) in enumerate([('Seedance', 'bytedance.png', 'Seedance (ByteDance)'), ('وKling', 'kling.png', 'Kling'), ('وWan', 'wan.ico', 'Wan')]):
        it.append(icon(820 - i * 280, 1000, s.w(wd, after=tv), logo=LG(lg), size=90, label=lab, ls=24))
    return s, it, bg_face(20)

# ---------------------------------------------------------------- 21 how agents work (v2 note 59)
@short(21, 'how_agents_work', 'الـ agent مش بيرسم الفيديو.. بيكتب كود')
def s21():
    # v3 review note 6: kids' voices between the pauses came from the v11 MIX -> the pieces come from the voice stem only
    s = Short([(*snap(781.5, 809.4), 'voice'), (*snap(812.0, 827.0), 'voice')])
    # captions: the transcript put «After» before «لبرنامجك» and «Remotion» twice -> say it as spoken
    ws = []
    for i, w in enumerate(s.words):
        if ws and w['w'] == ws[-1]['w']: continue
        if w['w'] == 'After' and i + 1 < len(s.words) and s.words[i + 1]['w'].startswith('لبرنامجك'): continue
        if w['w'].startswith('Effects') and not (ws and ws[-1]['w'].endswith('After')): w = {**w, 'w': 'After ' + w['w']}
        ws.append(w)
    s.words = ws
    it = []; p2 = s.t(snap(812.0, 827.0)[0]); tb = s.w('المتصفح')
    for i, (wd, lg, lab) in enumerate([('Claude', 'claude.svg', 'Claude Code'), ('وCodex', 'openai-codex.png', 'Codex'), ('وAntigravity', 'antigravity.png', 'Antigravity'), ('Qwen', 'qwen.png', 'Qwen Code')]):
        it.append(icon(190 if i < 2 else 890, 450 + (i % 2) * 210, s.w(wd), s.w('بيرسم') - 0.1, logo=LG(lg), size=80, label=lab, ls=24))
    tw = s.w('بيرسم')
    it.append(icon(540, 880, tw, tb - 0.1, emo='writing_hand', size=100, label='مش بيرسم.. بيكتب كود'))
    lib = [('Remotion', 'remotion.png', 'موشن', 820, 1100), ('وthree.js', 'threejs.ico', '3D', 540, 1100), ('وffmpeg', 'ffmpeg.ico', 'قص وتجميع', 260, 1100),
           ('وBlender', 'blender.svg', 'Blender بالبايثون', 680, 1330), ('وWhisper', 'whisper.png', 'الكلام', 400, 1330)]
    for wd, lg, lab, x, y in lib:
        t = s.w(wd, after=tw); it.append(link(540, 990, x, y - 60, t, tb - 0.1, op=0.5, sw=4)); it.append(icon(x, y, t, tb - 0.1, logo=LG(lg), size=76, label=lab, ls=24))
    it.append(card(540, 1050, 640, V5 + 'v10__claude_chrome_official.mp4', tb, p2 - 0.1, label='Claude in Chrome: المتصفح', ls=28, skip=0))
    it.append(icon(190, 520, s.w('بالماوس'), p2 - 0.1, emo='computer_mouse', size=90, label='ماوس وكيبورد', ls=24))
    it.append(icon(890, 520, s.w('بتتجدول'), p2 - 0.1, emo='alarm_clock', size=90, label='وإنت نايم', ls=24))
    it.append(hub(540, 880, 'سكريبت لبرنامجك نفسه', p2, emo='scroll', size=32))
    tq = s.w('أمثلة', after=p2)
    for i, (wd, lg, lab) in enumerate([('After', 'after-effects.svg', 'After Effects'), ('وPhotoshop', 'photoshop.svg', 'Photoshop'), ('وPremiere', 'premiere-pro-official.png', 'Premiere'),
                                       ('وBlender', 'blender.svg', 'Blender'), ('وDaVinci', 'davinci-resolve.png', 'DaVinci')]):
        it.append(icon(820 - (i % 3) * 280 if i < 3 else 680 - (i - 3) * 280, 1070 + (i // 3) * 230, s.w(wd, after=p2), tq - 0.1, logo=LG(lg), size=76, label=lab, ls=24))
    it.append(card(620, 1150, 440, V5 + 'channel__thumb_5C4KNFiJFjA.jpg', tq, label='After Effects ← كود', ls=26))
    it.append(card(220, 1140, 170, V5 + 'channel__qr_5C4KNFiJFjA.png', tq + 0.3, ar=1, bw=6))
    return s, it, {**bg_face(21), 'dim': 0}   # v3 review note 5: no dark layer on the twin, the same HeyGen clip (no new generation)

# ---------------------------------------------------------------- 22 tricks 7-15 (v2 notes 60-62)
@short(22, 'ai_tricks_part2', '8 تريكات AI تانية بتوفر وقت')
def s22():
    s = Short([snap(1207.0, 1252.6)])
    it = []
    VF = 'projects/aiworld/shorts/v916/'
    ws = ['سبعة', 'تمانية', 'تسعة', 'عشرة', 'حداشر', 'اتناشر', 'تلاتاشر', 'أربعتاشر']
    T = []; after = 0
    for w in ws:   # note 61: each on ITS number (the first «أربعتاشر» is «-14 LUFS», not trick 14)
        t = s.w(w, after=after if w != 'أربعتاشر' else T[-1] + 0.5); T.append(t); after = t + 0.3
    T.append(s.dur)
    # note 62: one example at a time (picture / video), gone when the next comes; note 60: a real picture or clip for every trick
    ex = [('framed_picture', '7. ثبّت الشخصية بصور مرجع', [(V5 + 'v6__refs_plus_sheet.jpg', None, 580)]),
          ('money_bag', '8. رخيص الأول.. 4K في الآخر', [(V5 + 'v10__upscale_before.jpg', 'رخيص', 400), (V5 + 'v10__upscale_after.jpg', '4K', 400)]),
          ('scissors', '9. قص الصمت + الشابترز من Whisper', [(V5 + 'web__faster_whisper_card.png', None, 660)]),
          ('level_slider', '10. stems من Suno: وطّي المزيكا', [(V5 + 'evidence_shots_v1__suno_edit.png', None, 660)]),
          ('loudspeaker', '11. صوت يوتيوب: -14 LUFS', None),
          ('mobile_phone', '12. reframe 9:16 + نفس الكابشن', [(V5 + 'clips_v1__clip_006_C01.mp4', '16:9', 460), (VF + 'clip_006_C01.mp4', '9:16', 190)]),
          ('package', '13. مكتبة لوجوهات بمصدرها', 'logos'),   # v3 review note 7: real tool logos from the net, each with its site (not his own logo/sheet)
          ('card_index', '14-15. كارت لكل ستايل', [(S2 + 'styles/cover_07.jpg', None, 170), (S2 + 'styles/cover_16.jpg', None, 170), (S2 + 'styles/cover_19.jpg', None, 170)])]
    for i, (e, lab, pics) in enumerate(ex):
        a, o = T[i], T[i + 1] - 0.1
        it.append(icon(540, 880, a, o, emo=e, size=80, label=lab, ls=30))
        if pics is None:
            it.append(wave(540, 1200, a + 0.3, o, w=640, h=150)); continue
        if pics == 'logos':   # official logo files (brand/logos-tools/index.md) + the site each one came from
            lg = [('heygen.ico', 'heygen.com'), ('elevenlabs.png', 'elevenlabs.io'), ('higgsfield.png', 'higgsfield.ai'), ('suno.png', 'suno.com'),
                  ('claude.svg', 'claude.com'), ('remotion.png', 'remotion.dev'), ('blender.svg', 'blender.org'), ('kling.png', 'klingai.com')]
            for j, (f, site) in enumerate(lg):
                it.append(icon(870 - (j % 4) * 220, 1130 + (j // 4) * 230, a + 0.3 + 0.08 * j, o, logo=LG(f), size=86, label=site, ls=24))
            continue
        n = len(pics); W_ = sum(p[2] for p in pics) + 40 * (n - 1); x = 540 + W_ / 2
        for j, (src, l2, w) in enumerate(pics):
            x -= w / 2
            ar = 9 / 16 if ('v916' in src or 'styles/' in src) else None
            kw = dict(ar=ar) if ar else {}
            if src.endswith('.jpg') and 'refs_plus' in src: kw['ar'] = 1.6
            it.append(card(round(x), 1235, w, src, a + 0.3 + 0.2 * j, o, label=l2, ls=26, skip=0, **kw))
            x -= w / 2 + 40
    return s, it, bg_face(22)

# ---------------------------------------------------------------- 23 the human's role (v2 note 63)
@short(23, 'human_role', 'الـ AI إيد سريعة.. بس مين اللي بيقوله؟')
def s23():
    s = Short([snap(1288.9, 1319.0)])
    it = []
    td = s.w('دور'); tm = s.w('مثال')
    it.append(icon(190, 480, s.w('إيد'), td - 0.1, emo='robot', size=100, label='الـ AI: إيد سريعة', ls=24))
    it.append(icon(890, 480, s.w('محتاج'), td - 0.1, emo='person', size=100, label='محتاج حد يقوله ويراجع', ls=24))
    it.append(hub(540, 870, 'دور الإنسان', td, tm - 0.1, emo='person_raising_hand', size=32))
    for wd, e, lab, x, y in [('الفكرة', 'light_bulb', 'الفكرة والهدف', 820, 1080), ('والذوق', 'artist_palette', 'الذوق والاختيار', 540, 1080), ('والمراجعة', 'pencil', 'المراجعة والتصحيح', 260, 1080),
                             ('المصادر', 'books', 'المصادر', 680, 1320), ('والمسؤولية', 'shield', 'المسؤولية', 400, 1320)]:
        t = s.w(wd, after=td); it.append(link(540, 910, x, y - 60, t, tm - 0.1, op=0.5, sw=4)); it.append(icon(x, y, t, tm - 0.1, emo=e, size=84, label=lab, ls=24))
    it.append(card(540, 1030, 700, 'projects/aiworld/v6/imgs/output__keyframes_v4_test_compare.jpg', tm, s.w('والاسم') - 0.1, label='اتجرب كذا مرة لحد ما بقى قريب', ls=28))
    it.append(icon(800, 1000, s.w('والاسم'), emo='confused_face', size=90, label='الاسم اتنطق غلط.. اتصلح', ls=26))
    it.append(card(300, 1020, 400, 'projects/aiworld/v6/imgs/bts__decisions.png', s.w('ومعلومات'), label='اتراجعت على المواقع الرسمية', ls=24))
    it.append(icon(540, 1330, s.w('غير', after=tm + 5), emo='warning', size=80, label='من غيرها كان هيطلع فيه غلط', ls=26))
    return s, it, bg_face(23)

# ---------------------------------------------------------------- 24 the AI is not a magician (v2 notes 64-65)
@short(24, 'ai_not_magic', 'فيديو كامل بالـ AI.. خد كام يوم؟')
def s24():
    s = Short([snap(1603.2, 1627.9)])
    # note 65: the long video's thumbnail WITH its length, on the side the whole short
    it = [card(240, 430, 360, 'projects/aiworld/shorts/thumb_v11.jpg', 0.05, dur='27:24', durSize=30)]
    it.append(hub(690, 560, 'الـ AI مش ساحر', 0.3, emo='magic_wand', size=34))
    it.append(icon(800, 780, s.w('خمس'), emo='calendar', size=100, label='5 أيام شغل مع الـ AI', ls=26))
    for i in range(3):   # the skills = the real style covers (not a squeezed strip)
        it.append(card(380 - i * 130, 820, 115, S2 + f'styles/cover_{["07", "16", "19"][i]}.jpg', s.w('skills') + 0.12 * i, ar=9 / 16))
    it.append(text(250, 960, 'skills متمرّنة قبل كده', s.w('skills') + 0.4, size=26))
    it.append(icon(800, 1080, s.w('المعرفة'), emo='light_bulb', size=100, label='معرفة علي: الحلقة والسكريبت', ls=26))
    it.append(card(300, 1110, 380, V5 + 'v10__versions_strip.jpg', s.w('عشر'), label='أكتر من 10 نسخ', ls=26))
    it.append(icon(540, 1310, s.w('مثابرة'), emo='flexed_biceps', size=76, label='مثابرة.. بس أسهل من الشغل اليدوي', ls=26))
    ex = {}
    face, cov = batch_face(s)   # note 64: the wide talking circle (v11 twin windows, 94 % covered, holes bridged)
    if face: ex['face'] = face
    return s, it, ex
