"""<reel>.txt beside every ep03 reel (format read by reels-publisher: العناوين: / الوصف: with ONE #hashtag line / الكومنت المثبت:).
Films reels = English + Arabic (Aly: «اكتب كل حاجة انجليزي و عربي علشان الفيديو ده ممكن ينتشر بشكل منفصل»).
Sources per news item come from the episode description (output/ep03_description_youtube.txt). No YouTube link, no posting order (rule 2026-10-21)."""
import json, os, re, sys
sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.join(HERE, '..', '..', '..', 'projects', 'النشرة الأسبوعية', '2026-12-12 ep03')
OUT = os.path.join(EP, 'output', 'reels'); os.makedirs(OUT, exist_ok=True)
desc = open(os.path.join(EP, 'output', 'ep03_description_youtube.txt'), encoding='utf-8').read().splitlines()
src = {}; cur = None
for l in desc:
    m = re.match(r'^(\d)\. ', l)
    if m: cur = int(m.group(1)); src[cur] = []
    elif cur and l.startswith('   - '): src[cur].append(l[5:])
    elif cur and not l.strip(): cur = None if src.get(cur) else cur
stats = json.load(open(os.path.join(EP, 'research', 'reels', 'film_stats.json'), encoding='utf-8'))
PLANS = [(19, 270), (19, 270), (59, 1200), (35, 1200), (129, 3000), (59, 3000), (250, 6000), (110, 6000), (375, 9000), (150, 9000)]
RATE = round(sum(p / c for p, c in PLANS) / len(PLANS), 4)   # average credit price of all plans (Aly v2)
usd = lambda x: f'${x:,.0f}' if x >= 100 else f'${x:.2f}'
PIN_NEWS = 'الحلقة كاملة على القناة: «فاتك إيه؟» الحلقة 3 (8 أخبار في حوالي 7 دقايق). انهي خبر يهمك أكتر؟'


def write(name, titles, body, tags, pin):
    t = 'العناوين:\n' + '\n'.join(titles) + '\n\nالوصف:\n' + body.strip() + '\n\n' + tags + '\n\nالكومنت المثبت:\n' + pin + '\n'
    open(os.path.join(OUT, name + '.txt'), 'w', encoding='utf-8').write(t); print(name, len(body))


NEWS = {
    '01_gpt63_astra': (1, ['GPT-6.3 Astra: الـ model اللي بيسمع ويشوف الفيديو بنفسه', 'OpenAI نزّلت GPT-6.3 Astra', 'AI بيصحح عزف البيانو وهو بيتفرج!'],
                       'OpenAI نزّلت GPT-6.3 Astra، model بيفهم الفيديو والصوت مع بعض، مش بيحوّل الفيديو لكلام وصور. وفي فيديو OpenAI نفسه بيقولوا إن كل اللي فيه معمول بـ Astra.',
                       '#فاتك_إيه #OpenAI #GPT #الذكاء_الاصطناعي #AI'),
    '04_dynamic_thumbnails': (4, ['YouTube: الثمبنيل بقى بيتحرك', 'لحد 3 thumbnails للفيديو الواحد على YouTube', 'الـ dynamic thumbnails وصلت YouTube'],
                              'YouTube بدأت تنزّل الـ dynamic thumbnails: لحد 3 صور للفيديو الواحد بتتقلب قدام المشاهد.',
                              '#فاتك_إيه #YouTube #يوتيوب #ثمبنيل #صناع_المحتوى'),
    '05_nanobanana3_cora': (5, ['Nano Banana 3 + Canva Cora في أسبوع واحد', 'Google نزّلت Nano Banana 3 و Canva نزّلت Cora', 'عدّل حاجة واحدة في الصورة والباقي يفضل زي ما هو'],
                            'Google نزّلت Nano Banana 3: بتعدّل حاجة واحدة في الصورة والباقي يفضل زي ما هو، layers و upscale لحد 8K. و Canva نزّلت Cora: assistant واحد يعمل بوسترات ومواقع وعروض وخطة حملة كاملة من طلب واحد.',
                            '#فاتك_إيه #NanoBanana #Gemini #Canva #جرافيك_ديزاين'),
    '06_time_claude_duet': (6, ['TIME اختارت Dario Amodei شخصية السنة', 'شخصية السنة 2026 + Claude Duet', 'Claude بيكمّل الشغل وانت ماشي في الشارع'],
                            'مجلة TIME اختارت Dario Amodei (رئيس Anthropic) شخصية السنة 2026، و Claude Duet خرج من الـ research preview: بيكمّل الشغل وانت ماشي في الشارع.',
                            '#فاتك_إيه #Claude #Anthropic #TIME #الذكاء_الاصطناعي'),
    '07_chinese_cars_update': (7, ['تحديث: أمريكا منعت العربيات الصيني', 'مجلس النواب الأمريكي وافق على منع العربيات الصيني', 'من الحلقة اللي فاتت للنهاردة: قانون العربيات الصيني عدّى'],
                               'في الحلقة 2 (5 ديسمبر) قلنا إن الكونجرس اتفق على قانون يمنع العربيات المتصلة بالنت اللي ليها علاقة بالصين (وروسيا وإيران وكوريا الشمالية)، والتصويت ممكن يبقى الأسبوع الجاي. '
                               'والجديد: مجلس النواب وافق عليه بالإجماع يوم 9 ديسمبر، والخطوة الجاية مجلس الشيوخ.',
                               '#فاتك_إيه #أمريكا #الصين #عربيات #أخبار_التكنولوجيا'),
}
for name, (n, titles, body, tags) in NEWS.items():
    s = [x for x in src.get(n, []) if 'youtu.be' not in x]
    write(name, titles, body + '\n\nالمصادر:\n' + '\n'.join(s) + '\n\nمن «فاتك إيه؟» الحلقة 3، نشرة أسبوعية لأخبار الجرافيكس والفيديو والـ AI. الحلقة معمولة بمساعدة الـ AI (المذيع والصوت HeyGen).',
          tags, PIN_NEWS)

NOTE = ('How the cost is estimated: credits spent on each film (shown on its Higgsfield page) × the AVERAGE credit price of all Higgsfield plans today '
        '(Starter, Plus, Ultra 3,000 / 6,000 / 9,000, monthly and annual = $0.04 per credit, higgsfield.ai/pricing). It is an estimate: the real price depends on the plan, '
        'and free / unlimited generations are not counted.\n'
        'التكلفة تقديرية: الكريدتس اللي اتصرفت على كل فيلم (مكتوبة في صفحته على Higgsfield) × متوسط سعر الكريدت في كل باقات Higgsfield النهارده '
        '(Starter و Plus و Ultra بأحجامها، شهري وسنوي = 0.04 دولار للكريدت). السعر الحقيقي بيختلف حسب الباقة، والتوليد المجاني أو الـ unlimited مش محسوب.')
FILMS = {
    'talent': ('03a_talent_contest_films', 'Higgsfield Talent Contest', 'مسابقة المواهب من Higgsfield', 'https://higgsfield.ai/contests/talent-contest?tab=winners', 2642),
    'festival': ('03b_festival_films', 'Higgsfield Global Film Festival', 'مهرجان Higgsfield للأفلام', 'https://higgsfield.ai/contests/higgsfield-global-film-festival?tab=winners', 5000)}
for key, (name, en, ar, url, entered) in FILMS.items():
    fl = [x for x in stats if x['contest'] == key]
    win = [x for x in fl if not x['not_winner']]
    top = max(win, key=lambda x: x['prize']); cheap = min(win, key=lambda x: x['credits'])
    cost = sum(x['credits'] for x in win) * RATE
    lines = []
    for x in sorted(fl, key=lambda x: (x['not_winner'], -x['prize'])):
        p = "didn't win · مكسبش (my first AI film, one week into learning AI · أول فيلم AI أعمله، بعد أسبوع بس من تعلم الـ AI)" if x['not_winner'] else f"${x['prize']:,}"
        lines.append(f"{x['title']} (@{x['handle']}) · prize {p} · cost ≈ {usd(x['credits'] * RATE)} ({x['credits']:,} credits) · {x['url']}")
    titles = [f"{len(win)} AI films won $1,000,000. Cost of each? | {len(win)} فيلم AI كسبوا مليون دولار… كل واحد كلّف كام؟",
              f"This AI film cost ≈ {usd(top['credits'] * RATE)} and won ${top['prize']:,} | فيلم AI كلّف حوالي {usd(top['credits'] * RATE)} وكسب {top['prize']:,} دولار",
              f"{en}: cost vs prize | التكلفة قصاد الجايزة"]
    body = (f"All {len(win)} winning films of the {en} ($1,000,000 in prizes, {entered:,} films entered), counted down to first place. "
            f"Every film here is made with AI. For each one: a clip, the prize, and an estimate of what it cost to make. Total cost of all winners ≈ {usd(cost)}; "
            f"lowest cost film: {cheap['title']} ≈ {usd(cheap['credits'] * RATE)}.\n"
            f"كل الأفلام الـ {len(win)} الكسبانة في {ar} (جوايز مليون دولار، واشترك {entered:,} فيلم)، بالعد التنازلي لحد المركز الأول. "
            f"كل الأفلام دي معمولة بالـ AI. ولكل فيلم: مقطع منه، والجايزة، وتقدير لتكلفته. تكلفة الأفلام الكسبانة كلها حوالي {usd(cost)}، "
            f"وأقل فيلم تكلفة: {cheap['title']} بحوالي {usd(cheap['credits'] * RATE)}.\n\n{NOTE}\n\n"
            f"Winners · الفايزين: {url}\nPrices · الأسعار: https://higgsfield.ai/pricing.md\n\nFilms · الأفلام:\n" + '\n'.join(lines) +
            "\n\nFrom «Fatek Eh?» weekly news, episode 3 · من «فاتك إيه؟» الحلقة 3")
    write(name, titles, body, '#AIFilm #Higgsfield #AI #فيلم_AI #فاتك_إيه #الذكاء_الاصطناعي',
          'Which film would you give first place? · انهي فيلم كنت هتديله المركز الأول؟ (الـ QR في كل كارت بيوديك للفيلم كامل)')
