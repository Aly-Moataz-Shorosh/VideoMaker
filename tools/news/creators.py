"""CREATORS sweep (Aly 2026-12-04: YouTubers were a weak spot; Nosohy's comeback after 5 months was found by Aly, not by me).
Reads the latest uploads of every channel in creators.json and lists what came out inside the week window, with views,
and flags a COMEBACK when the previous upload was more than COMEBACK_DAYS before (that is news on its own).

  python tools/news/creators.py <from YYYY-MM-DD> <to YYYY-MM-DD> <out.md>

creators.json: Aly's own YouTube Recap channels first (his audience = his taste), then big Egyptian/Arab and global creators.
Add a channel whenever Aly names one. Upload dates come from yt-dlp's approximate dates (good to ~1 day); check the real
date on the video page before it goes in the script.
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
