"""Weekly news show database (Aly 2026-11-29): no news is told twice; an update of an old story points back to the episode that told it.

One SQLite file: projects/النشرة الأسبوعية/news.db (override with env NEWS_DB). Backup text copy: data/weekly-news/news.json (in git).

Tables
  episodes  number, record_date, week_from, week_to, title, youtube_url, thumbnail, status (draft/published)
  stories   one topic thread across weeks (e.g. "Higgsfield Soul ID"), entities = names that identify it
  items     one news item in one week: kind new/update, status candidate/picked/aired/dropped, episode + order + start second
  sources   per item: url, publisher, date, exact quote, marked screenshot, checked 0/1

Commands (Claude runs them, Aly never has to)
  python tools/news/news_db.py init
  python tools/news/news_db.py check "<headline>" [--url URL] [--ent "Higgsfield,Soul ID"]   -> is it old? which episode?
  python tools/news/news_db.py add <candidates.json>        -> adds items, auto-matches old stories (prints NEW / UPDATE / DUPLICATE)
  python tools/news/news_db.py episode <N> --from YYYY-MM-DD --to YYYY-MM-DD [--title T]
  python tools/news/news_db.py pick <N> <item_id> <item_id> ...   (in on-screen order; others of the week stay candidate)
  python tools/news/news_db.py link <item_id> --new | --story ID [--changed "what is new"]   (fix a wrong auto-match)
  python tools/news/news_db.py drop <item_id> ... [--why TEXT]
  python tools/news/news_db.py export <N> [out.json]        -> everything the render needs (items, sources, callbacks + QR)
  python tools/news/news_db.py sources <N>                  -> sources block for the YouTube description
  python tools/news/news_db.py publish <N> --url https://youtu.be/ID [--thumb path] [--starts starts.json]   (starts = {item_id: second})
  python tools/news/news_db.py list [--week N] [--story ID] [--status S]
  python tools/news/news_db.py backup

candidates.json = list of {headline_ar, headline_en, summary_ar, category, event_date, importance 1-5,
  entities: [..], what_changed (only for an update), story_id (optional, force a thread),
  sources: [{url, publisher, published_date, quote, screenshot}]}
"""
import argparse, datetime as dt, difflib, json, os, re, sqlite3, sys

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
SHOW = os.path.join(ROOT, 'projects', 'النشرة الأسبوعية')
DB = os.environ.get('NEWS_DB') or os.path.join(SHOW, 'news.db')
BACKUP = (os.path.join(os.path.dirname(os.environ['NEWS_DB']), 'news_backup.json') if os.environ.get('NEWS_DB')
          else os.path.join(ROOT, 'data', 'weekly-news', 'news.json'))

CATEGORIES = ['ai', 'models', 'higgsfield', 'graphics', 'art', 'video', 'film', 'tech', 'cs', 'digital',
              'products', 'youtubers', 'industry', 'other']

SCHEMA = """
CREATE TABLE IF NOT EXISTS episodes(
  number INTEGER PRIMARY KEY, record_date TEXT, week_from TEXT, week_to TEXT, title TEXT,
  youtube_url TEXT, thumbnail TEXT, status TEXT DEFAULT 'draft', published_at TEXT);
CREATE TABLE IF NOT EXISTS stories(
  id INTEGER PRIMARY KEY, title_ar TEXT, title_en TEXT, category TEXT, entities TEXT, first_seen TEXT);
CREATE TABLE IF NOT EXISTS items(
  id INTEGER PRIMARY KEY, story_id INTEGER REFERENCES stories(id),
  headline_ar TEXT, headline_en TEXT, summary_ar TEXT, what_changed TEXT,
  category TEXT, event_date TEXT, importance INTEGER DEFAULT 3,
  kind TEXT DEFAULT 'new',            -- new | update
  refers_item_id INTEGER,             -- the aired item an update points back to
  status TEXT DEFAULT 'candidate',    -- candidate | picked | aired | dropped
  drop_reason TEXT, needs_review INTEGER DEFAULT 0, match_note TEXT,
  episode INTEGER REFERENCES episodes(number), ep_order INTEGER, start_sec REAL,
  added_at TEXT);
CREATE TABLE IF NOT EXISTS sources(
  id INTEGER PRIMARY KEY, item_id INTEGER REFERENCES items(id), url TEXT, publisher TEXT,
  published_date TEXT, quote TEXT, screenshot TEXT, checked INTEGER DEFAULT 0);
CREATE INDEX IF NOT EXISTS ix_src_url ON sources(url);
"""

# ---------- matching ----------
AR_MARKS = re.compile(r'[ً-ْـ]')
STOP = set('the a an and or of to in on for with is are new now its it from by at as this that how why what will can has have '
           'في من على الى إلى عن مع و ال ده دي هو هي بقى اللي جديد جديدة'.split())


def norm(s):
    s = AR_MARKS.sub('', (s or '').lower())
    s = s.replace('أ', 'ا').replace('إ', 'ا').replace('آ', 'ا').replace('ة', 'ه').replace('ى', 'ي')
    return re.sub(r'[^\w\s]', ' ', s)


def toks(s):
    return {t for t in norm(s).split() if t not in STOP and len(t) > 1}


def norm_url(u):
    u = (u or '').strip().lower()
    u = re.sub(r'^https?://(www\.)?', '', u)
    u = re.sub(r'[?#].*$', '', u)
    return u.rstrip('/')


def sim(a, b):
    ta, tb = toks(a), toks(b)
    if not ta or not tb:
        return 0.0
    jac = len(ta & tb) / len(ta | tb)
    seq = difflib.SequenceMatcher(None, ' '.join(sorted(ta)), ' '.join(sorted(tb))).ratio()
    return max(jac, seq * 0.85)


def ents(x):
    if isinstance(x, str):
        x = x.split(',')
    return {norm(e).strip() for e in (x or []) if norm(e).strip()}


def matches(con, headline_en='', headline_ar='', url='', entities=None, limit=5):
    """Old items that look like the same news / same story -> [(score, why, title_sim, row)].
    score 1.0 = same source url. A shared company name alone is NOT a story (small bonus only)."""
    out = []
    nu = norm_url(url)
    ent = ents(entities)
    for r in con.execute('SELECT i.*, s.entities AS s_ent FROM items i LEFT JOIN stories s ON s.id=i.story_id'):
        score, why, t = 0.0, [], 0.0
        if nu:
            for (su,) in con.execute('SELECT url FROM sources WHERE item_id=?', (r['id'],)):
                if norm_url(su) == nu:
                    score, why, t = 1.0, ['same url'], 1.0
        if score < 1:
            t = max(sim(headline_en, r['headline_en']), sim(headline_ar, r['headline_ar']))
            e = ent & ents(r['s_ent'])
            score = t + 0.15 * min(len(e), 2)
            why = [f'title {t:.2f}'] + ([f'names {",".join(sorted(e))}'] if e else [])
        if score >= 0.35:
            out.append((min(score, 1.0), ' + '.join(why), t, r))
    out.sort(key=lambda x: -x[0])
    return out[:limit]


# ---------- helpers ----------
def connect():
    os.makedirs(os.path.dirname(DB), exist_ok=True)
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    con.executescript(SCHEMA)
    return con


def now():
    return dt.datetime.now().isoformat(timespec='seconds')


def ep_row(con, n):
    r = con.execute('SELECT * FROM episodes WHERE number=?', (n,)).fetchone()
    if not r:
        sys.exit(f'episode {n} not found (make it: episode {n} --from .. --to ..)')
    return r


def yt_id(url):
    m = re.search(r'(?:youtu\.be/|v=|shorts/|live/)([\w-]{11})', url or '')
    return m.group(1) if m else None


def yt_at(url, sec):
    vid = yt_id(url)
    return f'https://youtu.be/{vid}?t={int(sec or 0)}' if vid else url


def describe(r):
    ep = f"ep{r['episode']:02d}" if r['episode'] else '-'
    return f"#{r['id']} [{r['status']}/{r['kind']}] {ep} {r['event_date'] or ''} | {r['headline_en'] or r['headline_ar']}"


# ---------- commands ----------
def cmd_init(a):
    connect().close()
    print('db ready:', DB)


def cmd_check(a):
    con = connect()
    m = matches(con, a.headline, a.headline, a.url, a.ent)
    if not m:
        print('NEW — nothing like it in the db')
    for score, why, t, r in m:
        print(f'{verdict(score, t):14s} {score:.2f} ({why})  {describe(r)}')


def verdict(score, t):
    """DUPLICATE needs the same url or a near-identical title; SAME STORY = title + shared names."""
    return 'DUPLICATE' if t >= 0.8 else 'SAME STORY' if score >= 0.6 else 'maybe related'


def cmd_add(a):
    con = connect()
    data = json.load(open(a.file, encoding='utf-8'))
    for c in data:
        urls = [s.get('url') for s in c.get('sources', []) if s.get('url')]
        best = None
        for u in urls or ['']:
            m = matches(con, c.get('headline_en', ''), c.get('headline_ar', ''), u, c.get('entities'))
            if m and (not best or m[0][0] > best[0]):
                best = m[0]
        story_id, kind, refers, review, note = c.get('story_id'), 'new', None, 0, ''
        v = verdict(best[0], best[2]) if best else ''
        if v == 'DUPLICATE' and not c.get('what_changed'):
            print(f"DUPLICATE skipped: {c.get('headline_en') or c.get('headline_ar')}\n    = {describe(best[3])} ({best[1]})")
            continue
        if v in ('DUPLICATE', 'SAME STORY') and not story_id:
            story_id = best[3]['story_id']
            review, note = (0 if c.get('what_changed') else 1), f"matched #{best[3]['id']} {best[0]:.2f} ({best[1]})"
        if story_id:
            aired = con.execute("SELECT id FROM items WHERE story_id=? AND status='aired' ORDER BY episode DESC LIMIT 1",
                                (story_id,)).fetchone()
            if aired:
                kind, refers = 'update', aired['id']
        else:
            cur = con.execute('INSERT INTO stories(title_ar,title_en,category,entities,first_seen) VALUES(?,?,?,?,?)',
                              (c.get('headline_ar'), c.get('headline_en'), c.get('category'),
                               ','.join(c.get('entities', [])), c.get('event_date') or now()[:10]))
            story_id = cur.lastrowid
        if c.get('entities'):   # grow the story's names
            old = con.execute('SELECT entities FROM stories WHERE id=?', (story_id,)).fetchone()['entities'] or ''
            allx = [e for e in old.split(',') if e] + [e for e in c['entities'] if e not in old.split(',')]
            con.execute('UPDATE stories SET entities=? WHERE id=?', (','.join(allx), story_id))
        cur = con.execute('''INSERT INTO items(story_id,headline_ar,headline_en,summary_ar,what_changed,category,event_date,
                             importance,kind,refers_item_id,needs_review,match_note,added_at) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)''',
                          (story_id, c.get('headline_ar'), c.get('headline_en'), c.get('summary_ar'), c.get('what_changed'),
                           c.get('category'), c.get('event_date'), c.get('importance', 3), kind, refers, review, note, now()))
        iid = cur.lastrowid
        for s in c.get('sources', []):
            con.execute('INSERT INTO sources(item_id,url,publisher,published_date,quote,screenshot,checked) VALUES(?,?,?,?,?,?,?)',
                        (iid, s.get('url'), s.get('publisher'), s.get('published_date'), s.get('quote'),
                         s.get('screenshot'), 1 if s.get('checked') else 0))
        flag = '  <- CHECK: same story but no what_changed' if review else ''
        print(f"{'UPDATE' if kind == 'update' else 'NEW':6s} #{iid} story {story_id} {note} | "
              f"{c.get('headline_en') or c.get('headline_ar')}{flag}")
    con.commit()


def cmd_episode(a):
    con = connect()
    con.execute('''INSERT INTO episodes(number,record_date,week_from,week_to,title) VALUES(?,?,?,?,?)
                   ON CONFLICT(number) DO UPDATE SET week_from=excluded.week_from, week_to=excluded.week_to,
                   title=COALESCE(excluded.title, episodes.title)''',
                (a.n, now()[:10], getattr(a, 'from'), a.to, a.title))
    con.commit()
    print(f'episode {a.n}: {getattr(a, "from")} -> {a.to}')


def cmd_pick(a):
    con = connect()
    ep_row(con, a.n)
    bad = [i for i in a.ids if not con.execute("SELECT 1 FROM items WHERE id=? AND status IN ('candidate','picked')", (i,)).fetchone()]
    if bad:
        sys.exit(f'not pickable (missing, aired or dropped): {bad}')
    con.execute("UPDATE items SET status='candidate', episode=NULL, ep_order=NULL WHERE episode=? AND status='picked'", (a.n,))
    for k, iid in enumerate(a.ids, 1):
        con.execute("UPDATE items SET status='picked', episode=?, ep_order=? WHERE id=?", (a.n, k, iid))
    con.commit()
    for r in con.execute('SELECT * FROM items WHERE episode=? ORDER BY ep_order', (a.n,)):
        print(r['ep_order'], describe(r) + ('  <- REVIEW the story match first (link --new / --story)' if r['needs_review'] else ''))


def cmd_link(a):
    """Fix a wrong auto-match: --new = its own story, --story ID = join that thread (update if the thread aired)."""
    con = connect()
    r = con.execute('SELECT * FROM items WHERE id=?', (a.id,)).fetchone()
    if a.new:
        sid = con.execute('INSERT INTO stories(title_ar,title_en,category,first_seen) VALUES(?,?,?,?)',
                          (r['headline_ar'], r['headline_en'], r['category'], r['event_date'] or now()[:10])).lastrowid
    else:
        sid = a.story
    aired = con.execute("SELECT id FROM items WHERE story_id=? AND status='aired' AND id<>? ORDER BY episode DESC LIMIT 1",
                        (sid, a.id)).fetchone()
    con.execute('UPDATE items SET story_id=?, kind=?, refers_item_id=?, needs_review=0, what_changed=COALESCE(?,what_changed) WHERE id=?',
                (sid, 'update' if aired else 'new', aired['id'] if aired else None, a.changed, a.id))
    con.commit()
    print(describe(con.execute('SELECT * FROM items WHERE id=?', (a.id,)).fetchone()), '-> story', sid)


def cmd_drop(a):
    con = connect()
    for iid in a.ids:
        con.execute("UPDATE items SET status='dropped', drop_reason=?, episode=NULL WHERE id=?", (a.why, iid))
    con.commit()
    print('dropped', a.ids)


def episode_data(con, n, qr_dir=None):
    ep = dict(ep_row(con, n))
    items = []
    for r in con.execute('SELECT * FROM items WHERE episode=? ORDER BY ep_order', (n,)):
        it = dict(r)
        it['sources'] = [dict(s) for s in con.execute('SELECT * FROM sources WHERE item_id=?', (r['id'],))]
        if r['kind'] == 'update' and r['refers_item_id']:
            old = con.execute('SELECT * FROM items WHERE id=?', (r['refers_item_id'],)).fetchone()
            oe = con.execute('SELECT * FROM episodes WHERE number=?', (old['episode'],)).fetchone()
            cb = {'item_id': old['id'], 'headline_ar': old['headline_ar'], 'episode': old['episode'],
                  'episode_date': ((oe['published_at'] or '')[:10] or oe['record_date']) if oe else None, 'episode_title': oe['title'] if oe else None,
                  'thumbnail': oe['thumbnail'] if oe else None,
                  'url': yt_at(oe['youtube_url'], old['start_sec']) if oe and oe['youtube_url'] else None,
                  'start_sec': old['start_sec']}
            if cb['url'] and qr_dir:
                import qrcode
                os.makedirs(qr_dir, exist_ok=True)
                cb['qr'] = os.path.join(qr_dir, f"qr_ep{old['episode']:02d}_item{old['id']}.png")
                qrcode.make(cb['url'], border=2).save(cb['qr'])
            it['callback'] = cb
        items.append(it)
    ep['items'] = items
    return ep


def cmd_export(a):
    con = connect()
    out = a.out or os.path.join(SHOW, f'ep{a.n:02d}.json')
    d = episode_data(con, a.n, qr_dir=os.path.join(os.path.dirname(os.path.abspath(out)), 'qr'))
    json.dump(d, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    miss = [f"#{i['id']}" for i in d['items'] if not i['sources'] or not all(s['checked'] for s in i['sources'])]
    print(f'{out}: {len(d["items"])} items, {sum("callback" in i for i in d["items"])} callbacks')
    if miss:
        print('WARNING sources not checked (quote + marked screenshot):', ' '.join(miss))


def cmd_sources(a):
    con = connect()
    d = episode_data(con, a.n)
    lines = ['المصادر:']
    for i in d['items']:
        lines.append(f"{i['ep_order']}. {i['headline_ar'] or i['headline_en']}")
        for s in i['sources']:
            lines.append(f"   - {s['publisher'] or ''}: {s['url']}")
        if i.get('callback') and i['callback'].get('url'):
            lines.append(f"   - اتكلمنا عنه في الحلقة {i['callback']['episode']}: {i['callback']['url']}")
    print('\n'.join(lines))


def cmd_publish(a):
    con = connect()
    ep_row(con, a.n)
    con.execute("UPDATE episodes SET youtube_url=?, thumbnail=COALESCE(?,thumbnail), status='published', published_at=? WHERE number=?",
                (a.url, a.thumb, now(), a.n))
    starts = json.load(open(a.starts, encoding='utf-8')) if a.starts else {}
    for iid, sec in starts.items():
        con.execute('UPDATE items SET start_sec=? WHERE id=?', (float(sec), int(iid)))
    con.execute("UPDATE items SET status='aired' WHERE episode=? AND status='picked'", (a.n,))
    con.commit()
    no_t = [r['id'] for r in con.execute('SELECT id FROM items WHERE episode=? AND start_sec IS NULL', (a.n,))]
    print(f'episode {a.n} published; aired items have start seconds' + (f' except {no_t}' if no_t else ''))
    cmd_backup(a)


def cmd_list(a):
    con = connect()
    q, p = 'SELECT * FROM items WHERE 1=1', []
    if a.week:
        q += ' AND episode=?'; p.append(a.week)
    if a.story:
        q += ' AND story_id=?'; p.append(a.story)
    if a.status:
        q += ' AND status=?'; p.append(a.status)
    for r in con.execute(q + ' ORDER BY event_date, id', p):
        print(describe(r) + ('  [REVIEW]' if r['needs_review'] else ''))


def cmd_backup(a=None):
    con = connect()
    os.makedirs(os.path.dirname(BACKUP), exist_ok=True)
    d = {t: [dict(r) for r in con.execute(f'SELECT * FROM {t}')] for t in ('episodes', 'stories', 'items', 'sources')}
    json.dump(d, open(BACKUP, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('backup:', BACKUP, {k: len(v) for k, v in d.items()})


def main():
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest='cmd', required=True)
    sp.add_parser('init')
    p = sp.add_parser('check'); p.add_argument('headline'); p.add_argument('--url', default=''); p.add_argument('--ent', default='')
    p = sp.add_parser('add'); p.add_argument('file')
    p = sp.add_parser('episode'); p.add_argument('n', type=int); p.add_argument('--from', required=True)
    p.add_argument('--to', required=True); p.add_argument('--title')
    p = sp.add_parser('pick'); p.add_argument('n', type=int); p.add_argument('ids', type=int, nargs='+')
    p = sp.add_parser('link'); p.add_argument('id', type=int); g = p.add_mutually_exclusive_group(required=True)
    g.add_argument('--new', action='store_true'); g.add_argument('--story', type=int); p.add_argument('--changed')
    p = sp.add_parser('drop'); p.add_argument('ids', type=int, nargs='+'); p.add_argument('--why', default='')
    p = sp.add_parser('export'); p.add_argument('n', type=int); p.add_argument('out', nargs='?')
    p = sp.add_parser('sources'); p.add_argument('n', type=int)
    p = sp.add_parser('publish'); p.add_argument('n', type=int); p.add_argument('--url', required=True)
    p.add_argument('--thumb'); p.add_argument('--starts')
    p = sp.add_parser('list'); p.add_argument('--week', type=int); p.add_argument('--story', type=int); p.add_argument('--status')
    sp.add_parser('backup')
    a = ap.parse_args()
    globals()['cmd_' + a.cmd](a)


if __name__ == '__main__':
    main()
