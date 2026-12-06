"""<short>.txt beside every motion-course short (Aly's format, read by reels-publisher bulk.py): «العناوين:» (3 titles), «الوصف» with ONE
line of real #hashtags inside it, «الكومنت المثبت:». No YouTube link, no posting order (rules 2026-10-21 / 2026-10-30).
python -X utf8 make_mc_txt.py"""
import json, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
from mc_plan import PLAN, HOOK
from episodes import EP
from render_mc import SLUG, WORK, OUT, BEST, final_name
from script_v2 import TITLE2

for pid, v, title, rng, typ, kw in PLAN:
    if '--best' in sys.argv and pid not in BEST: continue
    title = TITLE2.get(pid, title)
    pf = WORK / f'props_{pid}.json'
    if not pf.exists(): continue
    p = json.load(open(pf, encoding='utf-8'))
    terms = [q['text'] for q in p['pills']]
    if v <= 25:
        gold = EP[v][1] if EP.get(v) else ''
        ep_line = f'من الحلقة {v} من كورس الموشن جرافيك بالعربي ({gold}).'
        more = f'الحلقة {v} كاملة على القناة، امسح الكود اللي في آخر الفيديو.'
        pin = f'الحلقة {v} كاملة على القناة 👈 والكورس كله 25 حلقة مجانًا.\nقولي في كومنت: إيه أكتر حاجة نفسك تتعلمها في After Effects؟'
    else:
        ep_line = 'من فيديو ختام كورس الموشن جرافيك بالعربي (25 حلقة).'
        more = 'فيديو الختام كامل على القناة، امسح الكود اللي في آخر الفيديو.'
        pin = 'لو خلصت الكورس: اعمل مشروع تخرج وارفعه على Behance وابعتهولنا في الجروب 👈\nوقولي في كومنت: خلصت الكورس ولا لسه؟'
    tags = ['#موشن_جرافيك', '#AfterEffects', '#افتر_افكتس', '#MotionGraphics', '#تعلم_موشن_جرافيك']
    clean = [re.sub(r'\W', '', re.sub(r'\s\d+$', '', re.split(r'[›→]', t)[-1].strip()).replace('&', 'and')) for t in terms[:2]]   # last word of a menu path, no numbers
    tags += ['#' + c for c in clean if 3 <= len(c) <= 16 and re.match(r'[A-Za-z]', c) and not c.startswith('Alt')]
    tags.append('#shorts')
    titles = [f'{title} | كورس الموشن جرافيك', f'{title} — After Effects بالعربي', HOOK.get(pid, title)]
    txt = ('العناوين:\n' + '\n'.join(titles) + '\n\nالوصف:\n' + f'{HOOK.get(pid, title)}\n{ep_line}\n{more}\n\n' + ' '.join(dict.fromkeys(tags)) +
           '\n\nالكومنت المثبت:\n' + pin + '\n')
    out = OUT / f'{final_name(pid)}.txt'
    OUT.mkdir(parents=True, exist_ok=True)
    out.write_text(txt, encoding='utf-8')
    print(out.name)
