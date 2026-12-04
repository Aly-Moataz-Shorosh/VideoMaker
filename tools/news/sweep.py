"""Weekly news SWEEP (Aly 2026-11-29): open every source in sources.json with real Chrome and list what is dated in the window.
Web search alone missed stories (Instinct, Higgsfield contests): read the sources themselves, then verify with evidence.py.

  python tools/news/sweep.py <from YYYY-MM-DD> <to YYYY-MM-DD> <out.md> [--only ai_creative,talk]

Dated lines (many formats) inside the window are listed per source with the text after the date (= headline).
'talk' pages (Techmeme, HN best, Reddit top of week...) have no clean dates: their top headlines are listed as they are.
A page that refuses (bot check) is reported, never bypassed.
"""
import datetime as dt, json, os, re, sys, time
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from evidence import browser  # real Chrome, images blocked

MON = {m: i + 1 for i, m in enumerate(['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec'])}
RX = [  # (regex, order) order: 'mdy' / 'dmy' / 'ymd'
    (re.compile(r'\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)[a-z]*\.?\s+(\d{1,2})(?:st|nd|rd|th)?,?\s+(20\d\d)\b', re.I), 'mdy'),
    (re.compile(r'\b(\d{1,2})\s+(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)[a-z]*\.?,?\s+(20\d\d)\b', re.I), 'dmy'),
    (re.compile(r'\b(20\d\d)[-/.](\d{1,2})[-/.](\d{1,2})\b'), 'ymd'),
    (re.compile(r'^(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)[a-z]*\.?\s+(\d{1,2})\b(?!,?\s*20\d\d)', re.I), 'md'),  # «Nov 24» at line start, no year
]
YEAR = [dt.date.today().year]
AR_MON = {m: i + 1 for i, m in enumerate(['يناير', 'فبراير', 'مارس', 'أبريل', 'مايو', 'يونيو', 'يوليو', 'أغسطس', 'سبتمبر', 'أكتوبر', 'نوفمبر', 'ديسمبر'])}
AR_MON.update({'إبريل': 4, 'ابريل': 4, 'اغسطس': 8, 'اكتوبر': 10})
AR_RX = re.compile(r'(\d{1,2})\s+(' + '|'.join(AR_MON) + r')\s*,?\s*(20\d\d)')  # Arabic sites (2026-12-04: youm7 / CNN Arabic gave 0)
AR_DIG = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')
REL = re.compile(r'\b(\d{1,2})\s+(day|days|hour|hours)\s+ago\b', re.I)


def dates_in(line):
    out = []
    line = line.translate(AR_DIG)
    for m in AR_RX.finditer(line):
        try: out.append((m.start(), m.end(), dt.date(int(m[3]), AR_MON[m[2]], int(m[1]))))
        except ValueError: pass
    for rx, order in RX:
        for m in rx.finditer(line):
            try:
                if order == 'mdy': d = dt.date(int(m[3]), MON[m[1][:3].lower()], int(m[2]))
                elif order == 'dmy': d = dt.date(int(m[3]), MON[m[2][:3].lower()], int(m[1]))
                elif order == 'md': d = dt.date(YEAR[0], MON[m[1][:3].lower()], int(m[2]))
                else: d = dt.date(int(m[1]), int(m[2]), int(m[3]))
                out.append((m.start(), m.end(), d))
            except (ValueError, KeyError):
                pass
    for m in REL.finditer(line):
        n = int(m[1]); out.append((m.start(), m.end(), dt.date.today() - dt.timedelta(days=n if m[2].lower().startswith('day') else 0)))
    return out


def main():
    a = sys.argv[1:]
    d0, d1, out = dt.date.fromisoformat(a[0]), dt.date.fromisoformat(a[1]), a[2]
    YEAR[0] = d1.year
    only = a[a.index('--only') + 1].split(',') if '--only' in a else None
    src = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sources.json'), encoding='utf-8'))
    jobs = [(g, u, 'official') for g, us in src['official'].items() for u in us] + [('talk', u, 'talk') for u in src['talk']['pages']]
    if only: jobs = [j for j in jobs if j[0] in only]
    from playwright.sync_api import sync_playwright
    md = [f'# News sweep {d0} -> {d1}  ({len(jobs)} sources)\n']
    with sync_playwright() as p:
        b, ctx = browser(p); pg = ctx.new_page()
        for g, u, kind in jobs:
            try:
                pg.goto(u, wait_until='domcontentloaded', timeout=45000); time.sleep(3)
                txt = pg.evaluate('() => document.body.innerText')
            except Exception as e:
                md.append(f'\n## [{g}] {u}\n- FAILED: {str(e)[:120]}'); print('FAIL', u)
                try: pg.close()
                except Exception: pass
                pg = ctx.new_page()  # a failed tab keeps a pending chrome-error navigation that breaks every next page
                continue
            if re.search(r'verify you are human|Enable JavaScript and cookies|Access denied|captcha', txt[:3000], re.I):
                md.append(f'\n## [{g}] {u}\n- REFUSED (bot check) -> use another source'); print('REFUSED', u); continue
            lines = [l.strip() for l in txt.split('\n') if l.strip()]
            hits = []
            if kind == 'official':
                for i, l in enumerate(lines):
                    for s, e, d in dates_in(l):
                        if d0 <= d <= d1:
                            head = (l[:s] + l[e:]).strip(' |·-–—,:')
                            if len(head) < 25:  # date on its own line -> headline is the next line(s)
                                head = ' | '.join(lines[i + 1:i + 3]) if len(head) < 5 else head + ' | ' + ' | '.join(lines[i + 1:i + 2])
                            hits.append(f'- {d}  {head[:230]}')
                hits = list(dict.fromkeys(hits))
            else:
                hits = [f'- {l[:200]}' for l in lines if 30 <= len(l) <= 200][:45]
            md.append(f'\n## [{g}] {u}  ({len(hits)})\n' + ('\n'.join(hits) if hits else '- nothing dated in the window (check by eye if the page has no dates)'))
            print(f'{len(hits):3d}  {u}')
        b.close()
    open(out, 'w', encoding='utf-8').write('\n'.join(md) + '\n')
    print('->', out)


if __name__ == '__main__':
    main()
