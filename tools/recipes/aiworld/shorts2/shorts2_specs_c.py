"""Shorts v2 — NEW shorts 15-24 (Aly 2026-11-28: «شوف اللي ناقص واعمله»): the parts of the long video no short covered yet
(images, video, voice + music, LLM vs agent, free on your PC, Codex + Chinese models, how agents work, tricks 7-15, the human's role,
«the AI is not a magician»). Same rules as the redo: little text, pictures/icons with small labels, maps that grow, CTA at the end."""
from shorts2_lib import *
from shorts2_reg import short

def end_video(it, s, t, Y, thumb, qr, label):
    """a video on the channel: its thumbnail WITH its QR (rule: never a YouTube QR without the thumbnail)"""
    it.append(card(540, Y + 700, 820, thumb, t, label=label))
    it.append(card(540, Y + 1190, 240, qr, t + 0.4, ar=1, label='امسح الكود', ls=26, bw=8))

# ---------------------------------------------------------------- 15 images
@short(15, 'ai_images', 'الصور بالـ AI: نوعين.. ومشكلة واحدة')
def s15():
    s = Short([snap(109.0, 148.6)])
    it = [hub(540, 380, 'الصور', 0.05, emo='framed_picture', size=36)]
    tk = s.w('كلام'); tp = s.w('وصورة')
    it.append(icon(820, 600, tk, emo='memo', size=100, label='وصف مكتوب', ls=28))
    it.append(link(700, 600, 540, 600, tk + 0.4, arrow=True))
    it.append(card(330, 600, 380, 'projects/aiworld/v6/imgs/keyframes_final__kf_019_C02a.png', tk + 0.6, label='صورة', ls=28))
    it.append(card(820, 900, 300, 'projects/aiworld/v6/imgs/keyframes_final__kf_019_C02a.png', tp, label='صورة', ls=28))
    it.append(link(660, 900, 540, 900, s.w('عدّل'), arrow=True))
    it.append(card(330, 900, 380, 'projects/aiworld/v6/imgs/keyframes_final__kf_019_C02a_EDIT_red_noBeard.png', s.w('عدّل'), label='عدّلها', ls=28))
    for i, (wd, e, lab) in enumerate([('غيّر', 'scissors', 'الخلفية'), ('امسح', 'sponge', 'امسح حاجة'), ('كمّل', 'left-right_arrow', 'برا الكادر'), ('بستايل', 'artist_palette', 'ستايل تاني')]):
        it.append(icon(860 - i * 220, 1210, s.w(wd), emo=e, size=80, label=lab, ls=24))
    Y = 1300; tm = s.w('أمثلة'); tpr = s.w('مشكلة'); tso = s.w('حلول')
    for i, (wd, lg, lab) in enumerate([('Nano', 'gemini.png', 'Nano Banana'), ('وGPT', 'openai.png', 'GPT Image'), ('وSeedream', 'seedance.ico', 'Seedream'), ('Higgsfield', 'higgsfield.png', 'Higgsfield')]):
        it.append(icon(860 - i * 220, Y + 440, s.w(wd, after=tm), logo=LG(lg), size=80, label=lab, ls=24))
    it.append(card(540, Y + 760, 760, V5 + 'output__keyframes_v2_test_compare.jpg', tpr, label='المشكلة: الشخصية تفضل هي هي', ls=28))
    for i, (wd, f, lab) in enumerate([('Soul', 'pages_v5__hf_character_crop.png', 'Soul ID'), ('مرجع', 'v6__refs_plus_sheet.jpg', 'صور مرجع'), ('LoRA', 'pages_v5__hf_lora_crop.png', 'LoRA على وشك')]):
        it.append(card(820 - i * 280, Y + 1150, 250, V5 + f, s.w(wd, after=tso), label=lab, ls=24))
    Y2 = 2700; tt = s.w('أدوات', after=tso)
    for i, (wd, f, lab) in enumerate([('تكبير', 'v5__demo_upscale.jpg', 'تكبير من غير ما تبوظ'), ('وشيل', 'v5__demo_bg_remove.jpg', 'شيل الخلفية'),
                                      ('ولوجوهات', 'v5__demo_logos.jpg', 'لوجوهات وفيكتور'), ('وثمبنيلز', 'v5__demo_thumbs.jpg', 'ثمبنيلز')]):
        it.append(card(780 if i % 2 == 0 else 300, Y2 + 560 + (i // 2) * 360, 420, V5 + f, s.w(wd, after=tt), label=lab, ls=26))
    return s, it, {'cam': [[tm - 0.2, Y], [tt - 0.2, Y2]]}

# ---------------------------------------------------------------- 16 video
@short(16, 'ai_video_family', 'الفيديو بالـ AI: العيلة كلها في دقيقة')
def s16():
    s = Short([snap(151.2, 203.6)])
    it = [hub(540, 380, 'الفيديو', 0.05, emo='clapper_board', size=36)]
    tk = s.w('كلام'); tp = s.w('وصورة'); tf = s.w('frame')
    it.append(icon(820, 600, tk, emo='memo', size=100, label='وصف', ls=28))
    it.append(link(700, 600, 540, 600, tk + 0.4, arrow=True))
    it.append(card(330, 600, 380, V5 + 'clips_v1__clip_029_C02b.mp4', tk + 0.6, label='فيديو', ls=28, skip=0))
    it.append(card(820, 900, 300, V5 + 'keyframes_final__kf_026_C02b.png', tp, label='صورة', ls=28))
    it.append(link(660, 900, 540, 900, tp + 0.4, arrow=True))
    it.append(card(330, 900, 380, V5 + 'clips_v1__clip_026_C02b.mp4', tp + 0.6, label='بقت فيديو', ls=28, skip=0))
    it.append(card(840, 1220, 240, V5 + 'v8__f032_first.jpg', s.w('أول', after=tf), label='أول صورة', ls=24))
    it.append(card(540, 1220, 240, V5 + 'v8__f032_last.jpg', s.w('وآخر', after=tf), label='آخر صورة', ls=24))
    it.append(card(240, 1220, 240, V5 + 'clips_v1__clip_032_C02b.mp4', s.w('النص', after=tf), label='اللي في النص', ls=24, skip=0))
    Y = 1300; tc = s.w('حركة'); tmo = s.w('الموديلات'); tv = s.w('video')
    for i, (wd, f, lab) in enumerate([('dolly', 'clips_v1__clip_006_C01.mp4', 'dolly'), ('orbit', 'clips_v1__clip_204_C11.mp4', 'orbit'), ('crane', 'clips_v1__clip_029_C02b.mp4', 'crane')]):
        it.append(card(830 - i * 290, Y + 500, 270, V5 + f, s.w(wd), label=lab, ls=26, skip=0))
    for i, (wd, lg, lab) in enumerate([('Seedance', 'seedance.ico', 'Seedance'), ('وKling', 'kling.png', 'Kling'), ('وVeo', 'veo.ico', 'Veo'), ('وWan', 'wan.ico', 'Wan'), ('وMiniMax', 'minimax.ico', 'MiniMax')]):
        it.append(icon(880 - i * 170, Y + 820, s.w(wd, after=tmo), logo=LG(lg), size=76, label=lab, ls=22))
    for i, (wd, f, lab) in enumerate([('video', 'clips_v1__clip_026_C02b.mp4', 'الأصلي'), ('الستايل', 'clips_v1__clip_028_C02b.mp4', 'ستايل'),
                                      ('شخصية', 'v9__v2v_character.mp4', 'شخصية'), ('المكان', 'v9__v2v_place.mp4', 'مكان')]):
        it.append(card(890 - i * 237, Y + 1140, 215, V5 + f, s.w(wd, after=tv - 0.1), label=lab, ls=24, skip=0, border='#E9B949' if i == 0 else None))
    Y2 = 2700; tg = s.w('Genjutsu'); te = s.w('تطويل')
    it.append(card(540, Y2 + 600, 760, V5 + 'v10__genjutsu_official.mp4', tg, label='Genjutsu: الحركة تتنقل لشخصيتك', ls=28, skip=0))
    for i, (wd, e, lab) in enumerate([('تطويل', 'play_button', 'تطويل'), ('وتكبيره', 'magnifying_glass_tilted_left', 'تكبير 4K'), ('الفريمات', 'film_frames', 'فريمات أكتر = ناعم')]):
        it.append(icon(820 - i * 280, Y2 + 1050, s.w(wd, after=te - 0.1), emo=e, size=100, label=lab, ls=26))
    Y3 = 4100; tq = s.w('وعندي')
    end_video(it, s, tq, Y3 - 300, V5 + 'channel__thumb_8d4jkySoXe4.jpg', V5 + 'channel__qr_8d4jkySoXe4.png', 'فيديو Genjutsu على القناة')
    return s, it, {'cam': [[tc - 0.2, Y], [tg - 0.2, Y2], [tq - 0.2, Y3 - 300]], 'hold': 3.0}

# ---------------------------------------------------------------- 17 voice + music
@short(17, 'ai_voice_music', 'الصوت والمزيكا بالـ AI')
def s17():
    s = Short([snap(252.0, 284.6), snap(288.5, 299.7)])
    it = [hub(540, 380, 'الصوت', 0.05, emo='studio_microphone', size=36)]
    br = [('text', 'speaker_high_volume', 'تكتب.. وهو يقرا', 820, 600), ('clone', 'studio_microphone', 'نسخة من صوتك', 260, 600),
          ('changer', 'shuffle_tracks_button', 'صوتك يتحول لصوت تاني', 820, 880), ('design', 'artist_palette', 'صوت جديد من وصف', 260, 880),
          ('مؤثرات', 'collision', 'مؤثرات من وصف', 820, 1160), ('وتنضيف', 'broom', 'تنضيف من الدوشة', 540, 1160), ('وفصل', 'scissors', 'فصل الصوت عن المزيكا', 260, 1160)]
    for wd, e, lab, x, y in br:
        t = s.w(wd); it.append(link(540, 420, x, y - 60, t, op=0.5, sw=4)); it.append(icon(x, y, t, emo=e, size=90, label=lab, ls=26))
    Y = 1300; th = s.w('والصراحة'); tw = s.w('والصوت', after=th)
    it.append(icon(540, Y + 520, th, emo='warning', size=110, label='النسخ السريعة لسه بتبان AI'))
    it.append(icon(540, Y + 820, tw, emo='trophy', size=110, label='الصوت اللي بتسمعه ده كسب'))
    it.append(wave(540, Y + 1060, tw + 0.3, w=560, h=110))
    Y2 = 2600; p2 = s.t(288.5)
    it.append(icon(540, Y2 + 430, p2, logo=LG('suno.png'), size=110, label='Suno: أغنية كاملة'))
    it.append(icon(800, Y2 + 720, s.w('الكلمات', after=p2), emo='memo', size=90, label='الكلمات', ls=26))
    it.append(icon(280, Y2 + 720, s.w('الستايل', after=p2), emo='artist_palette', size=90, label='الستايل', ls=26))
    tg = s.w('أغنية', after=p2 + 1)
    it.append(link(760, Y2 + 830, 620, Y2 + 900, tg, arrow=True)); it.append(link(320, Y2 + 830, 460, Y2 + 900, tg, arrow=True))
    it.append(icon(540, Y2 + 960, tg, emo='musical_notes', size=110, label='أغنية بصوت ومزيكا'))
    it.append(icon(540, Y2 + 1250, s.w('تعدل', after=p2), emo='pencil', size=90, label='v6: عدّل جزء بالكلام.. «خلّي الكورس كورال»', ls=26))
    return s, it, {'cam': [[th - 0.2, Y], [p2, Y2]]}

# ---------------------------------------------------------------- 18 LLM vs agent
@short(18, 'llm_vs_agent', 'يعني إيه LLM؟ ويعني إيه agent؟')
def s18():
    s = Short([snap(526.6, 563.3)])
    it = []
    tl = s.w('LLM'); ta = s.w('agent')
    it.append(icon(800, 470, tl, emo='brain', size=120, label='LLM: اتدرب على كلام كتير'))
    it.append(icon(280, 470, ta, emo='robot', size=120, label='agent = LLM ليه إيدين'))
    it.append(link(660, 470, 420, 470, ta, arrow=True))
    for i, (wd, e, lab) in enumerate([('بيفتح', 'open_file_folder', 'يفتح ملفات'), ('ويشغّل', 'gear', 'يشغّل برامج'), ('ويشوف', 'magnifying_glass_tilted_left', 'يشوف ويصلّح')]):
        x = 820 - i * 280; it.append(link(280, 600, x, 740, s.w(wd), op=0.5, sw=4)); it.append(icon(x, 820, s.w(wd), emo=e, size=90, label=lab, ls=26))
    tb = s.w('بتكلّمه')
    it.append(icon(800, 1130, tb, emo='speech_balloon', size=100, label='بتكلّمه وتفكّروا سوا', ls=26))
    it.append(link(690, 1130, 420, 1130, s.w('يشتغل'), arrow=True))
    it.append(icon(300, 1130, s.w('يشتغل'), emo='robot', size=100, label='وهو اللي يشتغل', ls=26))
    tg = s.w('التوليد')
    for i, lg in enumerate(['elevenlabs.png', 'higgsfield.png', 'heygen.ico', 'suno.png']):
        it.append(icon(750 - i * 140, 1370, tg + 0.15 * i, logo=LG(lg), size=64))
    Y = 1300; tc = s.w('مبقاش')
    it.append(card(540, Y + 520, 760, V5 + 'pages_v6__claude_new_chat.jpg', s.w('الشات', after=tc), ar=2.95, label='الشات: كلام وتفكير', ls=28))
    it.append(card(780, Y + 900, 400, V5 + 'v10__cowork_official.mp4', s.w('وCowork'), label='Cowork: ملفاتك وبرامجك', ls=26, skip=0))
    it.append(icon(280, Y + 880, s.w('وCode'), logo=LG('claude.svg'), size=110, label='Code: بيكتب كود', ls=26))
    it.append(icon(540, Y + 1230, s.w('يخلّص'), emo='check_mark_button', size=90, label='الكود علشان يخلّص شغلك إنت', ls=26))
    return s, it, {'cam': [[tc - 0.2, Y]]}

# ---------------------------------------------------------------- 19 free on your PC
@short(19, 'free_on_your_pc', 'فيديوهات AI ببلاش على جهازك')
def s19():
    s = Short([snap(499.7, 522.0)])
    it = []
    it.append(icon(540, 440, 0.1, logo=LG('comfyui.png'), size=120, label='ComfyUI: nodes على جهازك'))
    for i, (wd, lg, lab) in enumerate([('LTX', 'ltx.png', 'LTX 2.5: 4K + صوت'), ('وWan', 'wan.ico', 'Wan'), ('وFlux', 'flux.png', 'Flux: صور'), ('وQwen', 'qwen.png', 'Qwen')]):
        it.append(icon(780 if i % 2 == 0 else 300, 740 + (i // 2) * 260, s.w(wd), logo=LG(lg), size=100, label=lab, ls=26))
    it.append(icon(540, 1240, s.w('ضعيف'), emo='cloud', size=90, label='جهازك ضعيف؟ Comfy Cloud', ls=26))
    tt = s.w('تعرفها')
    for i, (wd, lg, lab) in enumerate([('Firefly', 'firefly.png', 'Firefly'), ('وRunway', 'runway.png', 'Runway'), ('وLuma', 'luma-card.png', 'Luma'), ('وCapCut', 'capcut.ico', 'CapCut')]):
        it.append(icon(810 - i * 180, 1365, s.w(wd, after=tt - 0.2), logo=LG(lg), size=56, label=lab, ls=20))
    return s, it, {}

# ---------------------------------------------------------------- 20 Codex + the Chinese models
@short(20, 'codex_and_china', 'مش Claude بس: Codex والموديلات الصيني')
def s20():
    s = Short([snap(736.3, 778.0)])
    s.words = [w for w in s.words if w['w'] not in ('بمتين.', 'وتصحيح')]
    it = []
    tc = s.w('Codex'); ta = s.w('تطبيق')
    it.append(icon(540, 410, tc, logo=LG('openai-codex.png'), size=100, label='Codex من OpenAI'))
    it.append(card(540, 720, 620, V5 + 'pages_v5__codex_app.png', ta, label='تطبيق Desktop زي Claude', ls=28))
    it.append(icon(820, 1060, s.w('skills'), emo='notebook', size=90, label='skills بنفس المعيار', ls=24))
    it.append(icon(540, 1060, s.w('Ollama'), logo=LG('ollama.png'), size=90, label='على جهازك: Ollama', ls=24))
    it.append(icon(260, 1060, s.w('LM'), logo=LG('lmstudio.ico'), size=90, label='LM Studio', ls=24))
    it.append(icon(700, 1300, s.w('Cursor'), logo=LG('cursor.png'), size=90, label='Cursor', ls=24))
    it.append(icon(380, 1300, s.w('وAntigravity'), logo=LG('antigravity.png'), size=90, label='Antigravity', ls=24))
    Y = 1300; tch = s.w('الصيني')
    it.append(hub(540, Y + 380, 'الموديلات الصيني', tch, emo='globe_showing_asia-australia', size=34))
    ch = [('Kimi', 'kimi.ico', 'Kimi K3.1'), ('وDeepSeek', 'deepseek.ico', 'DeepSeek V4.1'), ('وQwen', 'qwen.png', 'Qwen'),
          ('وGLM', 'glm.png', 'GLM'), ('وMiniMax', 'minimax.ico', 'MiniMax M3: كلام'), ('H3', 'minimax.ico', 'MiniMax H3: فيديو')]
    for i, (wd, lg, lab) in enumerate(ch):
        it.append(icon(820 - (i % 3) * 280, Y + 620 + (i // 3) * 260, s.w(wd, after=tch), logo=LG(lg), size=90, label=lab, ls=24))
    tv = s.w('وكتير', after=tch)
    for i, (wd, lg, lab) in enumerate([('Seedance', 'bytedance.png', 'Seedance (ByteDance)'), ('وKling', 'kling.png', 'Kling'), ('وWan', 'wan.ico', 'Wan')]):
        it.append(icon(820 - i * 280, Y + 1180, s.w(wd, after=tv), logo=LG(lg), size=90, label=lab, ls=24))
    return s, it, {'cam': [[tch - 0.3, Y]]}

# ---------------------------------------------------------------- 21 how agents work
@short(21, 'how_agents_work', 'الـ agent مش بيرسم الفيديو.. بيكتب كود')
def s21():
    s = Short([snap(781.5, 809.4), snap(812.0, 827.0)])
    it = []
    for i, (wd, lg, lab) in enumerate([('Claude', 'claude.svg', 'Claude Code'), ('وCodex', 'openai-codex.png', 'Codex'), ('وAntigravity', 'antigravity.png', 'Antigravity'), ('Qwen', 'qwen.png', 'Qwen Code')]):
        it.append(icon(860 - i * 220, 430, s.w(wd), logo=LG(lg), size=80, label=lab, ls=24))
    tw = s.w('بيرسم')
    it.append(icon(540, 700, tw, emo='writing_hand', size=110, label='مش بيرسم.. بيكتب كود'))
    lib = [('Remotion', 'remotion.png', 'موشن', 820, 960), ('وthree.js', 'threejs.ico', '3D', 540, 960), ('وffmpeg', 'ffmpeg.ico', 'قص وتجميع', 260, 960),
           ('وBlender', 'blender.svg', 'Blender بالبايثون', 680, 1230), ('وWhisper', 'whisper.png', 'الكلام', 400, 1230)]
    for wd, lg, lab, x, y in lib:
        t = s.w(wd, after=tw); it.append(link(540, 820, x, y - 60, t, op=0.5, sw=4)); it.append(icon(x, y, t, logo=LG(lg), size=80, label=lab, ls=24))
    Y = 1300; tb = s.w('المتصفح')
    it.append(card(540, Y + 560, 640, V5 + 'v10__claude_chrome_official.mp4', tb, label='Claude in Chrome: المتصفح', ls=28, skip=0))
    it.append(icon(780, Y + 980, s.w('بالماوس'), emo='computer_mouse', size=100, label='الكمبيوتر كله: ماوس وكيبورد', ls=26))
    it.append(icon(300, Y + 980, s.w('بتتجدول'), emo='alarm_clock', size=100, label='مهام بتتجدول.. وإنت نايم', ls=26))
    Y2 = 2600; p2 = s.t(snap(812.0, 827.0)[0])
    it.append(hub(540, Y2 + 380, 'سكريبت لبرنامجك نفسه', p2, emo='scroll', size=34))
    for i, (wd, lg, lab) in enumerate([('After', 'after-effects.svg', 'After Effects'), ('وPhotoshop', 'photoshop.svg', 'Photoshop'), ('وPremiere', 'premiere-pro-official.png', 'Premiere'),
                                       ('وBlender', 'blender.svg', 'Blender'), ('وDaVinci', 'davinci-resolve.png', 'DaVinci')]):
        it.append(icon(820 - (i % 3) * 280 if i < 3 else 680 - (i - 3) * 280, Y2 + 600 + (i // 3) * 240, s.w(wd, after=p2), logo=LG(lg), size=80, label=lab, ls=24))
    tq = s.w('أمثلة', after=p2)
    it.append(card(640, Y2 + 1180, 400, V5 + 'channel__thumb_5C4KNFiJFjA.jpg', tq, label='After Effects ← كود', ls=26))
    it.append(card(280, Y2 + 1160, 170, V5 + 'channel__qr_5C4KNFiJFjA.png', tq + 0.3, ar=1, bw=6))
    return s, it, {'cam': [[tb - 0.3, Y], [p2, Y2]]}

# ---------------------------------------------------------------- 22 tricks 7-15
@short(22, 'ai_tricks_part2', '8 تريكات AI تانية بتوفر وقت')
def s22():
    s = Short([snap(1207.0, 1252.6)])
    it = []
    tr = [('سبعة', 'framed_picture', '7. ثبّت الشخصية بصور مرجع'), ('تمانية', 'money_bag', '8. رخيص الأول.. 4K في الآخر'),
          ('تسعة', 'scissors', '9. قص الصمت + الشابترز من Whisper'), ('عشرة', 'level_slider', '10. stems: وطّي المزيكا'),
          ('حداشر', 'loudspeaker', '11. صوت يوتيوب: -14 LUFS'), ('اتناشر', 'mobile_phone', '12. reframe 9:16 + نفس الكابشن'),
          ('تلاتاشر', 'package', '13. مكتبة لوجوهات بمصدرها'), ('أربعتاشر', 'card_index', '14-15. كارت لكل ستايل')]
    for i, (wd, e, lab) in enumerate(tr):
        it.append(icon(790 if i % 2 == 0 else 290, 430 + (i // 2) * 265, s.w(wd), emo=e, size=115, label=lab, ls=28))
    ex = {}
    face, cov = batch_face(s)
    if face: ex['face'] = face
    return s, it, ex

# ---------------------------------------------------------------- 23 the human's role
@short(23, 'human_role', 'الـ AI إيد سريعة.. بس مين اللي بيقوله؟')
def s23():
    s = Short([snap(1288.9, 1319.0)])
    it = []
    it.append(icon(800, 470, s.w('إيد'), emo='robot', size=110, label='الـ AI: إيد سريعة'))
    it.append(link(690, 470, 420, 470, s.w('محتاج'), arrow=True))
    it.append(icon(300, 470, s.w('محتاج'), emo='person', size=110, label='محتاج حد يقوله ويراجع'))
    td = s.w('دور')
    it.append(hub(540, 720, 'دور الإنسان', td, emo='person_raising_hand', size=34))
    for wd, e, lab, x, y in [('الفكرة', 'light_bulb', 'الفكرة والهدف', 820, 960), ('والذوق', 'artist_palette', 'الذوق والاختيار', 540, 960), ('والمراجعة', 'pencil', 'المراجعة والتصحيح', 260, 960),
                             ('المصادر', 'books', 'المصادر', 680, 1230), ('والمسؤولية', 'shield', 'المسؤولية', 400, 1230)]:
        t = s.w(wd, after=td); it.append(link(540, 760, x, y - 60, t, op=0.5, sw=4)); it.append(icon(x, y, t, emo=e, size=90, label=lab, ls=26))
    Y = 1300; tm = s.w('مثال')
    it.append(card(540, Y + 560, 760, 'projects/aiworld/v6/imgs/output__keyframes_v4_test_compare.jpg', tm, label='اتجرب كذا مرة لحد ما بقى قريب', ls=28))
    it.append(icon(780, Y + 960, s.w('والاسم'), emo='confused_face', size=90, label='الاسم اتنطق غلط.. اتصلح', ls=26))
    it.append(card(300, Y + 960, 360, 'projects/aiworld/v6/imgs/bts__decisions.png', s.w('ومعلومات'), label='اتراجعت على المواقع الرسمية', ls=24))
    it.append(icon(540, Y + 1270, s.w('غير', after=tm + 5), emo='warning', size=80, label='من غيرها كان هيطلع فيه غلط', ls=26))
    return s, it, {'cam': [[tm - 0.2, Y]]}

# ---------------------------------------------------------------- 24 the AI is not a magician
@short(24, 'ai_not_magic', 'فيديو كامل بالـ AI.. خد كام يوم؟')
def s24():
    s = Short([snap(1603.2, 1627.9)])
    it = [hub(540, 400, 'الـ AI مش ساحر', 0.05, emo='magic_wand', size=38)]
    it.append(icon(800, 660, s.w('خمس'), emo='calendar', size=100, label='5 أيام شغل مع الـ AI', ls=26))
    it.append(card(300, 680, 380, V5 + 'styles__styles_strip_v10.jpg', s.w('skills'), ar=2.16, label='skills متمرّنة قبل كده', ls=26))
    it.append(icon(800, 980, s.w('المعرفة'), emo='light_bulb', size=100, label='معرفة علي: الحلقة والسكريبت', ls=26))
    it.append(card(300, 990, 380, V5 + 'v10__versions_strip.jpg', s.w('عشر'), label='أكتر من 10 نسخ', ls=26))
    it.append(icon(540, 1280, s.w('مثابرة'), emo='flexed_biceps', size=100, label='مثابرة.. بس أسهل من الشغل اليدوي', ls=26))
    return s, it, {}
