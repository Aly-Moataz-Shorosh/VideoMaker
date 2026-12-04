"""CREATORS sweep (Aly 2026-12-04: YouTubers were a weak spot; Nosohy's comeback after 5 months was found by Aly, not by me).
Reads the latest uploads of every channel in creators.json and lists what came out inside the week window, with views,
and flags a COMEBACK when the previous upload was more than COMEBACK_DAYS before (that is news on its own).

  python tools/news/creators.py <from YYYY-MM-DD> <to YYYY-MM-DD> <out.md>

creators.json: Aly's own YouTube Recap channels first (his audience = his taste), then big Egyptian/Arab and global creators.
Add a channel whenever Aly names one. Upload dates come from yt-dlp's APPROXIMATE dates: fine for the newest uploads, but older
ones can be WEEKS off (Nosohy's previous upload showed 2026-08-05, real 2026-07-08 -> the gap said 121 days, real 149).
Before a gap or date goes in the script, read the real date: yt-dlp --print upload_date <video url>.
"""
import datetime as dt, json, os, subprocess, sys
sys.stdout.reconfigure(encoding='utf-8')
COMEBACK_DAYS = 45
HERE = os.path.dirname(os.path.abspath(__file__))


def latest(handle, n=8):
    cmd = ['yt-dlp', '--js-runtimes', 'node', '--flat-playlist', '--playlist-end', str(n), '--encoding', 'utf-8',
           '--extractor-args', 'youtubetab:approximate_date',
           '--print', '%(upload_date)s\t%(view_count)s\t%(duration_string)s\t%(id)s\t%(title)s',
           f'https://www.youtube.com/{handle}/videos']
    r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
    rows = []
    for line in r.stdout.splitlines():
        p = line.split('\t')
        if len(p) < 5 or not p[0][:8].isdigit(): continue
        rows.append((dt.datetime.strptime(p[0][:8], '%Y%m%d').date(), p[1], p[2], p[3], p[4]))
    return rows, (r.stderr.strip().splitlines() or [''])[-1]


TRENDING = [('Egypt', 'https://kworb.net/youtube/trending/eg.html'), ('Saudi Arabia', 'https://kworb.net/youtube/trending/sa.html'),
            ('US', 'https://kworb.net/youtube/trending/us.html')]  # YouTube removed its Trending page (2025); kworb snapshots the country lists


MUSIC = __import__('re').compile(r'music video|official video|official audio|lyric|visualizer|كليب|توزيع|حصري|ft\.|feat\.|remix', 2)


def trending(n=25):
    """YouTube trending per country right now (Aly 2026-12-04: «شوف ال trending»). Run it more than once in the week: it is a snapshot."""
    import time
    sys.path.insert(0, os.path.join(HERE, '..'))
    from evidence import browser
    from playwright.sync_api import sync_playwright
    md = ['\n## YouTube trending now (kworb snapshot, overall table = incl. non-music; songs filtered out)']
    with sync_playwright() as p:
        b, ctx = browser(p); pg = ctx.new_page()
        for country, u in TRENDING:
            try:
                pg.goto(u, wait_until='domcontentloaded', timeout=45000); time.sleep(2)
                rows = pg.evaluate(r"""() => [...(document.querySelector('.overall table') || document.querySelector('table')).querySelectorAll('tr')].map(tr => { const a = tr.querySelector('a[href*="youtube.com/watch"], a[href*="youtu.be/"]');
                    return a ? [tr.innerText.replace(/\s+/g, ' ').trim(), a.href] : null; }).filter(Boolean)""")
            except Exception as e:
                md.append(f'- {country}: FAILED {str(e)[:100]}'); continue
            md.append(f'\n### {country}  {u}')
            rows = [r for r in rows if not MUSIC.search(r[0])]  # news = non-music
            md += [f'- {t[:180]}  {h}' for t, h in rows[:n]]
        b.close()
    return md


def main():
    d0, d1, out = dt.date.fromisoformat(sys.argv[1]), dt.date.fromisoformat(sys.argv[2]), sys.argv[3]
    src = json.load(open(os.path.join(HERE, 'creators.json'), encoding='utf-8'))
    md = [f'# Creators sweep {d0} -> {d1}\n', f'COMEBACK = previous upload more than {COMEBACK_DAYS} days before.\n']
    for group, chans in src['groups'].items():
        md.append(f'\n## {group}')
        for name, handle in chans.items():
            rows, err = latest(handle)
            if not rows:
                md.append(f'- {name} ({handle}): FAILED {err[:100]}'); print('FAIL', name); continue
            inwin = [r for r in rows if d0 <= r[0] <= d1]
            older = [r for r in rows if r[0] < d0]
            for r in inwin:
                gap = (r[0] - older[0][0]).days if older else None
                flag = f'  **COMEBACK after {gap} days**' if gap and gap > COMEBACK_DAYS and r == inwin[-1] else ''
                md.append(f'- {name}: {r[0]}  {r[1]} views  {r[2]}  https://youtu.be/{r[3]}  {r[4]}{flag}')
            if not inwin:
                md.append(f'- {name}: nothing new (last {rows[0][0]})')
            print(f'{len(inwin):2d}  {name}')
    open(out, 'w', encoding='utf-8').write('\n'.join(md) + '\n')
    print('->', out)


if __name__ == '__main__':
    main()
