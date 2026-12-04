"""DAILY ARCHIVE sweep (Aly 2026-12-04: «واضح ان في حاجات بتفوتك» — the US Chinese-car ban vote was missed).
Why it was missed: sweep.py reads every page as it is TODAY; talk pages (Techmeme, Verge, HN) only show the last ~24 h,
so Monday/Tuesday stories had already scrolled off. This script reads each DAY of the window from sites that keep a
dated archive, so every day gets the same chance:

  python tools/news/daily.py <from YYYY-MM-DD> <to YYYY-MM-DD> <out.md>

Sources per day:
  techmeme   = tech headlines as Techmeme showed them at the end of that day (www.techmeme.com/YYMMDD/h2355)
  mediagazer = media / creators / film-business headlines, same software (mediagazer.com/YYMMDD/h2355)
  hn         = Hacker News front page of that day (news.ycombinator.com/front?day=)
  wiki       = Wikipedia Portal:Current_events of that day (world + science/tech; a pointer list only, never a source)
Then: pick candidates here -> official page -> evidence.py (as before).
"""
import datetime as dt, os, sys, time
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from evidence import browser

JS_HEADS = {  # headline extraction per site; fall back to visible text lines
    'techmeme': "() => [...document.querySelectorAll('a.ourh')].map(a => a.innerText.trim())",
    'mediagazer': "() => [...document.querySelectorAll('a.ourh')].map(a => a.innerText.trim())",
    'hn': "() => [...document.querySelectorAll('.titleline > a')].map(a => a.innerText.trim() + '  (' + (a.closest('tr').nextElementSibling?.querySelector('.score')?.innerText || '') + ')')",
    'wiki': "() => [...document.querySelectorAll('.current-events-content li')].filter(li => !li.querySelector('ul')).map(li => { const h = li.closest('ul')?.previousElementSibling; return ((h && /^(P|DIV)$/.test(h.tagName)) ? '[' + h.innerText.trim() + '] ' : '') + li.innerText.trim(); })",
}


def urls(d):
    y = d.strftime('%y%m%d')
    if d >= dt.date.today():  # today's end-of-day archive does not exist yet -> the live front page
        return [('techmeme', 'https://www.techmeme.com/'), ('mediagazer', 'https://mediagazer.com/'),
                ('hn', 'https://news.ycombinator.com/best'),
                ('wiki', f'https://en.wikipedia.org/wiki/Portal:Current_events/{d.year}_{d.strftime("%B")}_{d.day}')]
    return [('techmeme', f'https://www.techmeme.com/{y}/h2355'), ('mediagazer', f'https://mediagazer.com/{y}/h2355'),
            ('hn', f'https://news.ycombinator.com/front?day={d}'),
            ('wiki', f'https://en.wikipedia.org/wiki/Portal:Current_events/{d.year}_{d.strftime("%B")}_{d.day}')]


def main():
    d0, d1, out = dt.date.fromisoformat(sys.argv[1]), dt.date.fromisoformat(sys.argv[2]), sys.argv[3]
    from playwright.sync_api import sync_playwright
    md = [f'# Daily archive sweep {d0} -> {d1}\n', 'Each day as the site showed it that day. Candidates only: verify on the official page.\n']
    with sync_playwright() as p:
        b, ctx = browser(p); pg = ctx.new_page()
        d = d0
        while d <= d1:
            md.append(f'\n# {d} ({d.strftime("%A")})')
            for name, u in urls(d):
                try:
                    pg.goto(u, wait_until='domcontentloaded', timeout=45000); time.sleep(2)
                    heads = [h for h in pg.evaluate(JS_HEADS[name]) if len(h) > 15]
                except Exception as e:
                    md.append(f'\n## {name} {u}\n- FAILED: {str(e)[:120]}'); print('FAIL', d, name)
                    try: pg.close()
                    except Exception: pass
                    pg = ctx.new_page(); continue
                heads = list(dict.fromkeys(heads))[:60]
                md.append(f'\n## {name}  ({len(heads)})  {u}\n' + '\n'.join(f'- {h[:260]}' for h in heads))
                print(f'{d} {name:10s} {len(heads)}')
            d += dt.timedelta(days=1)
        b.close()
    open(out, 'w', encoding='utf-8').write('\n'.join(md) + '\n')
    print('->', out)


if __name__ == '__main__':
    main()
