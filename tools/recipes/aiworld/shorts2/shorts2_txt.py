"""The .txt beside every short v2 (format = his posting script: «العناوين:» / «الوصف:» with ONE #hashtag line / «الكومنت المثبت:»).
01-14: the delivered text + the credit line of the skydive CTA (Commons photo, CC BY-SA 4.0); 15-24: new.
Run from work/:  python -X utf8 scripts/shorts2_txt.py"""
import os, re, json
OUT = '../output/shorts/v2'; OLD = '../output/shorts'
CREDIT = 'Aerial photo: Raimond Spekking / Wikimedia Commons (CC BY-SA 4.0)'
NEW = {
 15: ('ai_images', ['الصور بالـ AI: نوعين.. ومشكلة واحدة', 'من كلام لصورة.. ومن صورة لصورة', 'إزاي الشخصية تفضل هي هي في كل صورة؟'],
      'الصور بالـ AI نوعين: تكتب وصف فتطلع صورة، أو تدي صورة وتقول عدّل.\nوأكبر مشكلة إن الشخصية تفضل هي هي.. والحلول: Soul ID، صور مرجع، أو LoRA على وشك.',
      '#الذكاء_الاصطناعي #AI #صور_بالذكاء_الاصطناعي #Higgsfield #صناعة_المحتوى', 'بتستخدم أنهي موديل للصور؟ 👇'),
 16: ('ai_video_family', ['الفيديو بالـ AI: العيلة كلها في دقيقة', 'أول صورة وآخر صورة.. والموديل يعمل اللي في النص', 'غيّر الستايل والحركة تفضل زي ما هي'],
      'كلام لفيديو، صورة لفيديو، أول وآخر فريم، حركات الكاميرا بالاسم، video to video، وGenjutsu.\nوفيديو Genjutsu كامل على القناة.',
      '#الذكاء_الاصطناعي #AI #فيديو_بالذكاء_الاصطناعي #Seedance #Kling #Genjutsu', 'أنهي نوع جربته قبل كده؟ 👇'),
 17: ('ai_voice_music', ['الصوت والمزيكا بالـ AI', 'الصوت اللي بتسمعه ده كسب', 'أغنية كاملة من الكلمات والستايل'],
      'text to speech، نسخة من صوتك، changer، voice design، مؤثرات، تنضيف وفصل الصوت.. والنسخ السريعة لسه بتبان AI.\nوSuno بيعمل أغنية كاملة، وفي v6 تعدل جزء منها بالكلام.',
      '#الذكاء_الاصطناعي #AI #ElevenLabs #Suno #صوت', 'كنت هتعرف إن الصوت ده AI؟ 👇'),
 18: ('llm_vs_agent', ['يعني إيه LLM؟ ويعني إيه agent؟', 'الـ agent = LLM ليه إيدين', 'الفرق بين الشات والـ Cowork والـ Code'],
      'الـ LLM موديل اتدرب على كلام كتير فبيفهم ويكتب ويخطط.. والـ agent هو نفس الـ LLM بس ليه إيدين: بيفتح ملفات ويشغّل برامج ويصلّح.',
      '#الذكاء_الاصطناعي #AI #Claude #LLM #agent', 'بتستخدم الـ AI شات بس ولا agent؟ 👇'),
 19: ('free_on_your_pc', ['فيديوهات AI ببلاش على جهازك', 'ComfyUI: موديلات مفتوحة على جهازك', 'جهازك ضعيف؟ فيه حل'],
      'ComfyUI كانفاس nodes على جهازك بموديلات مفتوحة زي LTX 2.5 وWan وFlux وQwen.. ولو جهازك ضعيف فيه Comfy Cloud.',
      '#الذكاء_الاصطناعي #AI #ComfyUI #مجاني #صناعة_المحتوى', 'جربت ComfyUI قبل كده؟ 👇'),
 20: ('codex_and_china', ['مش Claude بس: Codex والموديلات الصيني', 'الموديلات الصيني بقت قوية جداً', 'Codex على جهازك بموديل مفتوح'],
      'Codex من OpenAI تطبيق Desktop بيدعم الـ skills، وتقدر تشغله بموديل على جهازك.\nوالموديلات الصيني بقت قوية: Kimi وDeepSeek وQwen وGLM وMiniMax.. وكتير من موديلات الفيديو أصلاً صيني.',
      '#الذكاء_الاصطناعي #AI #Codex #DeepSeek #Qwen', 'بتستخدم موديل صيني؟ أنهي واحد؟ 👇'),
 21: ('how_agents_work', ['الـ agent مش بيرسم الفيديو.. بيكتب كود', 'Remotion وthree.js وffmpeg وBlender', 'سكريبت لبرنامجك نفسه'],
      'الـ agent بيكتب كود بيستخدم libraries: Remotion للموشن، three.js للـ 3D، ffmpeg للقص، Blender بالبايثون، وWhisper للكلام.\nوكمان يكتبلك سكريبت لـ After Effects وPhotoshop وPremiere وDaVinci.',
      '#الذكاء_الاصطناعي #AI #ClaudeCode #Remotion #AfterEffects', 'عايز سكريبت لأنهي برنامج؟ 👇'),
 22: ('ai_tricks_part2', ['8 تريكات AI تانية بتوفر وقت', 'رخيص الأول.. والـ 4K في الآخر', 'تريكات المونتاج بالـ AI'],
      'ثبّت الشخصية بصور مرجع، رخيص الأول، قص الصمت أوتوماتيك، stems المزيكا، صوت يوتيوب، reframe للريلز، مكتبة لوجوهات، وكارت لكل ستايل.',
      '#الذكاء_الاصطناعي #AI #مونتاج #تريكات #صناعة_المحتوى', 'أنهي تريك هتجربه الأول؟ 👇'),
 23: ('human_role', ['الـ AI إيد سريعة.. بس مين اللي بيقوله؟', 'دور الإنسان في فيديو معمول بالـ AI', 'من غير المراجعة كان هيطلع فيه غلط'],
      'الـ AI إيد سريعة جداً، بس محتاج حد يقوله يعمل إيه ويراجع: الفكرة، الذوق، المراجعة، المصادر، والمسؤولية.',
      '#الذكاء_الاصطناعي #AI #صناعة_المحتوى #مراجعة', 'إنت بتراجع اللي الـ AI بيطلعه؟ 👇'),
 24: ('ai_not_magic', ['الـ AI مش ساحر', 'فيديو كامل بالـ AI.. خد 5 أيام و10 نسخ', 'محتاج مثابرة.. بس أسهل من الشغل اليدوي'],
      'الفيديو ده كله AI، بس أخد خمس أيام شغل وأكتر من عشر نسخ.. والـ skills والمعرفة اللي قبلها هي اللي خلّته يطلع.',
      '#الذكاء_الاصطناعي #AI #صناعة_المحتوى #مثابرة', 'كنت فاكر الـ AI بيعمل كل حاجة لوحده؟ 👇'),
}
os.makedirs(OUT, exist_ok=True)
def add_credit(txt):
    if CREDIT in txt: return txt
    lines = txt.split('\n'); i = next(k for k, l in enumerate(lines) if l.strip().startswith('#'))
    return '\n'.join(lines[:i] + [CREDIT] + lines[i:])
for f in sorted(os.listdir(OLD)):
    m = re.match(r'^(\d\d)_(.+)\.txt$', f)
    if not m or not os.path.exists(os.path.join(OLD, f[:-4] + '.mp4')) or f.startswith('song'): continue
    t = open(os.path.join(OLD, f), encoding='utf-8').read()
    if m.group(1) == '01': t = t.replace('\nوالقاعدة: أي وش أو صوت لحد حقيقي، بموافقته بس.', '')   # note 5: that part is out of the video
    if m.group(1) == '03': t = t.replace('فولّد نسخة رخيصة الأول.', 'فولّد نسخة رخيصة الأول.\nوعندي فيديو كامل عن تسعيرة Higgsfield على القناة (الكود في آخر الشورت).')
    open(os.path.join(OUT, f), 'w', encoding='utf-8').write(add_credit(t))
for n, (slug, titles, desc, tags, pin) in NEW.items():
    t = 'العناوين:\n' + '\n'.join(titles) + '\n\nالوصف:\n' + desc + '\nالفيديو الكامل (27 دقيقة) على قناتي.\n\n' + tags + '\n\nالكومنت المثبت:\n' + pin + '\n'
    open(os.path.join(OUT, f'{n:02d}_{slug}.txt'), 'w', encoding='utf-8').write(add_credit(t))
print(len(os.listdir(OUT)), 'txt in', OUT)
