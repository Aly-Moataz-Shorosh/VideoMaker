"""Evidence for on-screen facts (Aly's sourcing rule): fetch the page, check the exact quote, take a highlighted screenshot.

Usage (one evidence.json per project, list of {id, claim, url, quote, shot?}):
  python tools/evidence.py fetch <evidence.json>            -> <dir>/ev_cache/<hash>.txt  (rendered page text)
  python tools/evidence.py find  <evidence.json> <id> <regex> ...   -> matching sentences of that row's page
  python tools/evidence.py check <evidence.json>            -> is every quote verbatim on its page?
  python tools/evidence.py shoot <evidence.json> <outdir> [id ...]  -> PNG per row (only the ids given, if any): quote highlighted + banner (claim | url | date)
Rendered with real Chrome (Playwright, images blocked). Never bypass a bot check: a page that refuses = use another source.
"""
import hashlib, json, os, re, sys, time
sys.stdout.reconfigure(encoding='utf-8')
HL = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'highlight.js'), encoding='utf-8').read()
TEXT_JS = "() => { const r = document.querySelector('#mw-content-text') || document.querySelector('main') || document.body; return r.textContent; }"


def cache_of(evfile, url):
    d = os.path.join(os.path.dirname(os.path.abspath(evfile)), 'ev_cache'); os.makedirs(d, exist_ok=True)
    return os.path.join(d, hashlib.md5(url.encode()).hexdigest()[:12] + '.txt')


def browser(p, images=False):
    b = p.chromium.launch(channel='chrome', headless=os.environ.get('EV_HEADFUL') != '1', args=['--window-position=-2400,0'])
    ctx = b.new_context(viewport={'width': 1280, 'height': 900}, locale='en-US')
    if not images:   # text fetch only: images blocked for speed. SHOTS for the video always load images (Aly 2026-11-30: empty grey boxes)
        ctx.route(re.compile(r'.*\.(png|jpe?g|gif|webp|svg)(\?.*)?$', re.I), lambda r: r.abort())
    return b, ctx


# Aly 2026-11-30: a source shot = the page as a reader sees it: cookie popup REJECTED (never accept), login walls closed,
# images loaded, no empty boxes. clean() returns the number of broken / unloaded images still visible (must be 0).
DISMISS = re.compile(r'^\s*(no,? thanks|not now|maybe later|no thank you|cancel|skip|dismiss)\s*$', re.I)  # newsletter / sound prompts
REJECT = re.compile(r'^\s*(reject all|reject optional|reject|decline( all)?|only (necessary|essential)|necessary only|deny|refuse( all)?|continue without accepting|رفض.*)\s*$', re.I)
CLOSE_JS = '''() => {
  const vis = e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
  // close buttons of dialogs / login walls
  document.querySelectorAll('[role=dialog] [aria-label*="lose" i], [aria-modal=true] [aria-label*="lose" i], [role=dialog] [aria-label="Close"], div[aria-label="Close"]').forEach(b => { try { if (vis(b)) b.click(); } catch (e) {} });
  // hide consent / login overlays that are still there
  const sel = '#onetrust-banner-sdk,#onetrust-consent-sdk,.onetrust-pc-dark-filter,#CybotCookiebotDialog,.fc-consent-root,[id*=cookie i][class*=banner i],[class*=cookie-banner i],[id*=consent i],[class*=consent i],[role=dialog],[aria-modal=true]';
  document.querySelectorAll(sel).forEach(e => { const r = e.getBoundingClientRect(); if (r.width * r.height > 40000) e.style.setProperty('display', 'none', 'important'); });
  // big fixed full-screen dimmers
  [...document.querySelectorAll('body *')].forEach(e => { const cs = getComputedStyle(e); if ((cs.position === 'fixed') && e.getBoundingClientRect().width >= innerWidth * .9 && e.getBoundingClientRect().height >= innerHeight * .9 && parseFloat(cs.opacity || 1) > 0 && !e.querySelector('main,article')) e.style.setProperty('display', 'none', 'important'); });
  // fixed / sticky bars at the bottom (Facebook «Log in or sign up», sticky ads)
  [...document.querySelectorAll('body *')].forEach(e => { const cs = getComputedStyle(e); if (cs.position !== 'fixed' && cs.position !== 'sticky') return;
    const r = e.getBoundingClientRect(); if (r.top > innerHeight * .6 && r.width > innerWidth * .4 && r.height < innerHeight * .45) e.style.setProperty('display', 'none', 'important'); });
  // floating boxes in the middle of the screen: newsletter / «video will play with sound» modals, corner video players (Aly 2026-12-04 ep02:
  // THR newsletter popup, The Star sound prompt, TheWrap corner video). Any fixed element below the top bar and big enough = hidden.
  [...document.querySelectorAll('body *')].forEach(e => { const cs = getComputedStyle(e); if (cs.position !== 'fixed') return;
    const r = e.getBoundingClientRect(); if (r.top > 70 && r.width * r.height > 25000 && !e.dataset.evBanner) e.style.setProperty('display', 'none', 'important'); });
  document.querySelectorAll('video').forEach(v => { const r = v.getBoundingClientRect(); try { v.pause(); } catch (x) {}
    if (r.width < innerWidth * .45 && (r.right > innerWidth * .7) && r.bottom > innerHeight * .55) { const f = v.closest('div') || v; f.style.setProperty('display', 'none', 'important'); } });
  document.documentElement.style.overflow = 'auto'; document.body.style.overflow = 'auto';
  document.documentElement.style.setProperty('scroll-behavior', 'auto', 'important'); document.body.style.setProperty('scroll-behavior', 'auto', 'important');  // smooth scroll left shots at the page top (THR, Guardian)
}'''
BROKEN_JS = '''() => [...document.images].filter(i => { const r = i.getBoundingClientRect();
  return r.width > 24 && r.height > 24 && r.bottom > 0 && r.top < innerHeight && r.right > 0 && r.left < innerWidth && getComputedStyle(i).visibility !== 'hidden'
    && (!i.complete || i.naturalWidth === 0); }).length'''

CLIP_JS = '''() => { const m = document.querySelector('mark[style*="e8590c"]'); if (!m) return null; const r = m.getBoundingClientRect();
  if (r.top >= 40 && r.bottom <= innerHeight) return null;                       // already in view
  const y = Math.max(0, Math.round(r.top + scrollY - innerHeight / 2)); const d = document.querySelector('[data-ev-banner]');
  if (d) { d.style.position = 'absolute'; d.style.top = y + 'px'; }
  return {x: 0, y: y, width: innerWidth, height: innerHeight}; }'''


def clean(pg):
    try: pg.wait_for_load_state('networkidle', timeout=15000)
    except Exception: pass
    for _ in range(2):                                    # consent first (main frame + iframes)
        for fr in pg.frames:
            try:
                for b in fr.get_by_role('button').all()[:80]:
                    t = (b.inner_text(timeout=500) or '').strip()
                    if t and REJECT.match(t) and b.is_visible(): b.click(timeout=1500); time.sleep(.8); break
            except Exception: pass
    pg.keyboard.press('Escape'); time.sleep(.3)
    try:
        for b in pg.locator('button, a, [role=button]').all()[:400]:
            t = (b.inner_text(timeout=300) or '').strip()
            if t and DISMISS.match(t) and b.is_visible(): b.click(timeout=1500); time.sleep(.5)
    except Exception: pass
    pg.evaluate(CLOSE_JS)
    h = pg.evaluate('document.body.scrollHeight')          # scroll once so lazy images load
    for y in range(0, min(h, 9000), 700): pg.evaluate(f'window.scrollTo(0,{y})'); time.sleep(.25)
    pg.evaluate('window.scrollTo(0,0)'); time.sleep(.5)
    try: pg.wait_for_load_state('networkidle', timeout=10000)
    except Exception: pass
    pg.evaluate(CLOSE_JS)


def load(pg, url):
    pg.goto(url, wait_until='domcontentloaded', timeout=60000)
    time.sleep(2.5)


def fetch(evfile):
    from playwright.sync_api import sync_playwright
    urls = sorted({e['url'] for e in json.load(open(evfile, encoding='utf-8'))})
    with sync_playwright() as p:
        b, ctx = browser(p); pg = ctx.new_page()
        for u in urls:
            f = cache_of(evfile, u)
            if os.path.exists(f) and os.path.getsize(f) > 500: continue
            try:
                load(pg, u); t = pg.evaluate(TEXT_JS)
                open(f, 'w', encoding='utf-8').write(u + '\n' + t); print(len(t), u, flush=True)
            except Exception as ex:
                print('ERR', u, str(ex)[:100], flush=True); pg.close(); pg = ctx.new_page()
        b.close()


def text_of(evfile, url):
    f = cache_of(evfile, url)
    return open(f, encoding='utf-8').read() if os.path.exists(f) else None


def present(t, quote):
    parts = [re.escape(x) for x in quote.split()]
    return bool(re.search(r'(?:\s|\[[^\]]{0,12}\]|[‎‏­])*'.join(parts), t, re.I))


def find(evfile, rid, pats):
    e = next(e for e in json.load(open(evfile, encoding='utf-8')) if e['id'] == rid)
    t = text_of(evfile, e['url']) or ''
    for s in re.split(r'(?<=[.!?])\s+|\n+', t):
        if any(re.search(p, s, re.I) for p in pats): print(' *', s.strip()[:400])


def check(evfile):
    bad = 0
    for e in json.load(open(evfile, encoding='utf-8')):
        t = text_of(evfile, e['url'])
        ok = None if t is None else present(t, e['quote'])
        bad += ok is not True
        print('OK ' if ok else ('NO PAGE' if ok is None else 'MISSING'), e['id'], '|', e['quote'][:80])
    print('missing:', bad)


ROW_LIMIT = 150   # seconds per evidence row (load + mark + shot, 3 tries)

def shoot(evfile, out, only=None):
    from playwright.sync_api import sync_playwright
    ev = json.load(open(evfile, encoding='utf-8')); os.makedirs(out, exist_ok=True)
    with sync_playwright() as p:
        b, ctx = browser(p, images=True); pg = ctx.new_page()
        # watchdog (ep03: a page hung pg.evaluate for 4 hours - evaluate has no timeout):
        # a row taking > ROW_LIMIT s is marked TIMEOUT, the file is saved, and the run stops (rerun the rest with only=)
        import threading
        cur = {'e': None, 't': time.time()}
        def dog():
            while True:
                time.sleep(5)
                if cur['e'] is not None and time.time() - cur['t'] > ROW_LIMIT:
                    cur['e']['status'] = f'TIMEOUT > {ROW_LIMIT}s'; print(cur['e']['id'], cur['e']['status'], flush=True)
                    json.dump(ev, open(evfile, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
                    print('stopped: rerun the rows after', cur['e']['id'], flush=True); os._exit(3)
        threading.Thread(target=dog, daemon=True).start()
        for e in ev:
            if only and e['id'] not in only: continue
            cur['e'] = e; cur['t'] = time.time()
            e.setdefault('shot', e['id'] + '.png')
            for attempt in range(3):              # pages that reload themselves (Facebook) get another try
                try:
                    load(pg, e['url']); clean(pg)
                    if not pg.evaluate(HL, e['quote']):
                        e['status'] = 'NOT FOUND'; print(e['id'], 'NOT FOUND', flush=True); break
                    banner = f"{e['claim']} | {e['url']} | captured {time.strftime('%Y-%m-%d')}"
                    pg.evaluate("(t)=>{const d=document.createElement('div');d.textContent=t;d.dataset.evBanner='1';d.style.cssText='position:fixed;top:0;left:0;right:0;z-index:99999;background:#222;color:#fff;font:13px Arial;padding:6px 10px;direction:ltr;text-align:left';document.body.appendChild(d);}", banner)
                    time.sleep(1.2)
                    for _ in range(10):                            # images in view must be loaded
                        br = pg.evaluate(BROKEN_JS)
                        if br == 0: break
                        time.sleep(1)
                    pg.evaluate(CLOSE_JS)
                    pg.evaluate("()=>{const m=document.querySelector('mark[style*=\"e8590c\"]'); if(m) m.scrollIntoView({block:'center', behavior:'instant'});}"); time.sleep(.6)
                    clip = pg.evaluate(CLIP_JS)          # pages that refuse to scroll (THR, Guardian): crop the full page around the mark
                    if clip: pg.screenshot(path=os.path.join(out, e['shot']), full_page=True, clip=clip)
                    else: pg.screenshot(path=os.path.join(out, e['shot']))
                    e['broken'] = br
                    e['status'] = 'ok' if br == 0 else f'WARN {br} images not loaded'; print(e['id'], e['status'], flush=True); break
                except Exception as ex:
                    e['status'] = 'ERR ' + str(ex)[:80]; print(e['id'], e['status'], flush=True); pg.close(); pg = ctx.new_page()
        cur['e'] = None; b.close()
    json.dump(ev, open(evfile, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('ok', sum(e.get('status') == 'ok' for e in ev), 'of', len(ev))


if __name__ == '__main__':
    cmd, f = sys.argv[1], sys.argv[2]
    {'fetch': lambda: fetch(f), 'check': lambda: check(f), 'find': lambda: find(f, sys.argv[3], sys.argv[4:]),
     'shoot': lambda: shoot(f, sys.argv[3], sys.argv[4:])}[cmd]()
