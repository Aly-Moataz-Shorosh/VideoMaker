"""Props for the two silent contest FILMS reels of ep03 (comp fatek-films-reel, src/fatek/FilmsReel.tsx).
Aly 2026-12-12: «اعمل الخبر التالت على 2 ريل… عرض لافلام المسابقة… صورة من الموقع على صفحة المسابقة… مقياس بين حجم الفلوس…
Estimate كلف اد ايه بنائا على ال credits used و الفيلم كسب اد ايه… حاجة تعرف الناس ان كل دي افلام ai… كل حاجة انجليزي و عربي».
Data: research/reels/film_stats.json (Generations + Credits spent + Stack read from each film's Higgsfield page, 2026-12-12),
cost = credits x the LOWEST credit price on higgsfield.ai/pricing.md (Ultra 9,000 credits = $150/mo billed annually; evidence hfprice).
Order = countdown (smallest prize first, the 1st place last); Aly's own entry first in the Festival reel («مكسبش»).
Usage: python make_films_reel_ep03.py  -> tools/recipes/fatek/films_reel_{talent,festival}.json"""
import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..', '..')
PUB = os.path.join(ROOT, 'motion-library', 'public')
R = os.path.join(ROOT, 'projects', 'النشرة الأسبوعية', '2026-12-12 ep03', 'research')
sys.path.insert(0, HERE)
from ep03_data import PLACE, COUNTRY, NO_COUNTRY

# Aly 2026-12-12 v2 «حسبة الفلوس… غلط… حاول توصل لاقرب متوسط»: average credit price over ALL current individual plans on higgsfield.ai/pricing.md
# (Starter 270/$19, Plus 1,200 $59 or $35, Ultra 3,000 $129 or $59, 6,000 $250 or $110, 9,000 $375 or $150; monthly + annual, regular prices) = $0.040.
# Credit packs are not public on the site. Aly's own calculator (older pack prices) gave $0.0474.
EN_PLACE = {'1st': '1ST PLACE', '2nd': '2ND PLACE', '3rd': '3RD PLACE', 'Audience Choice': 'AUDIENCE CHOICE', 'World Concept': 'BEST WORLD CONCEPT',
            'Art Direction': 'BEST ART DIRECTION', 'Storytelling': 'BEST STORYTELLING', 'Wild Card': 'WILD CARD',
            'Character Performance': 'BEST CHARACTER PERFORMANCE', 'Honorable Mention': 'HONORABLE MENTION', 'Aly': 'MY OWN ENTRY'}
EN_COUNTRY = {'KR': 'South Korea', 'korea': 'South Korea', 'Sénégal': 'Senegal', 'Colombia - Venezuela': 'Colombia · Venezuela'}
STATS = {(s['contest'], s['n']): s for s in json.load(open(os.path.join(R, 'reels', 'film_stats.json'), encoding='utf-8'))}
PLANS = [(19, 270), (19, 270), (59, 1200), (35, 1200), (129, 3000), (59, 3000), (250, 6000), (110, 6000), (375, 9000), (150, 9000)]
RATE = round(sum(p / c for p, c in PLANS) / len(PLANS), 4)
NOTE = (f'Cost = "Credits spent" on each film\'s Higgsfield page × the AVERAGE credit price of all Higgsfield plans today '
        f'(${RATE:.2f}, monthly + annual, higgsfield.ai/pricing). An estimate: real prices differ by plan, and free / unlimited generations are not counted.')
NOTE_AR = (f'التكلفة تقديرية: الكريدتس اللي اتصرفت على كل فيلم، ومكتوبة في صفحته على Higgsfield، مضروبة في متوسط سعر الكريدت في كل باقات Higgsfield النهارده '
           f'وهو {RATE:.2f} دولار. السعر الحقيقي بيختلف حسب الباقة، والتوليد المجاني أو الـ unlimited مش محسوب.')


def films(contest, wfile, clipdir, qrdir):
    out = []
    for w in json.load(open(os.path.join(R, wfile), encoding='utf-8')):
        s = STATS[(contest, w['n'])]
        loc = w.get('location_on_profile') or ''
        if loc in NO_COUNTRY: loc = ''
        key = next((en for en in COUNTRY if en in loc), '')
        lost = bool(w.get('not_winner'))
        nn = f"{w['n']:02d}"
        clip = f'projects/fatek/ep03/reels/{clipdir}/{nn}_clip.mp4'
        if not os.path.exists(os.path.join(PUB, clip)): clip = f'projects/fatek/ep03/{clipdir}/{nn}_clip.mp4'
        out.append(dict(src=clip, qr=f'projects/fatek/ep03/{qrdir}/{nn}_qr.png', title=w['title'].replace('…', '...'), handle=w['handle'],
                        countryEn=EN_COUNTRY.get(key, key), countryAr=COUNTRY.get(key, ''),
                        placeEn=EN_PLACE['Aly' if lost else w['place']], placeAr='فيلمي أنا' if lost else PLACE[w['place']],
                        prize=0 if lost else w['prize'], credits=s['credits'], generations=s['generations'], stack=s['stack'], lost=lost,
                        **(dict(noteAr='أول فيلم AI أعمله، وكنت بقالي أسبوع واحد بس بتعلم AI', noteEn='My first AI film, one week into learning AI') if lost else {})))
    win = [x for x in out if not x['lost']]
    order = list(reversed(win))                       # winners.json is 1st..last -> countdown = reversed
    return [x for x in out if x['lost']] + order


END = dict(thumb='projects/fatek/ep03/ep03_thumb.jpg', qr='projects/fatek/ep03/qr_ep03.png', nameEn='«Fatek Eh?» weekly news · Episode 3', nameAr='فاتك إيه؟ · الحلقة 3', dur=150)
for name, contest, wfile, clipdir, en, ar, shot, entered, per in [
        ('talent', 'talent', 'higgsfield_winners/winners.json', 'win', 'Higgsfield Talent Contest', 'مسابقة المواهب من Higgsfield',
         'projects/fatek/ep03/reels/hero_talent.png', 2642, 240),
        ('festival', 'festival', 'festival_winners/winners.json', 'fest', 'Higgsfield Global Film Festival', 'مهرجان Higgsfield للأفلام',
         'projects/fatek/ep03/reels/hero_festival.png', 5000, 255)]:
    F = films(contest, wfile, clipdir, clipdir)
    P = dict(contest=dict(nameEn=en, nameAr=ar, shot=shot, total=1000000, entered=entered, site='higgsfield.ai/contests'),
             rate=RATE, rateNote=NOTE, rateNoteAr=NOTE_AR, films=F, hookDur=105, per=per, sumDur=150, end=END)
    p = os.path.join(HERE, f'films_reel_{name}.json'); json.dump(P, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    tot = 105 + len(F) * per + 150 + 150
    print(name, len(F), 'films |', tot, 'frames =', round(tot / 30, 1), 's | prizes', sum(x['prize'] for x in F),
          '| cost ≈ $%d' % round(sum(x['credits'] for x in F if not x['lost']) * RATE))
    for x in F: print('  ', x['placeEn'], '|', x['title'], '|', x['countryEn'], '|', '$%d' % x['prize'], '| ≈$%.0f' % (x['credits'] * RATE), '|', x['src'].split('/')[-2])
for f in ['projects/fatek/ep03/ep03_thumb.jpg']:
    if not os.path.exists(os.path.join(PUB, f)): print('!! missing', f)
