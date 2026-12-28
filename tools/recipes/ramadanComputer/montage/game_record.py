"""Real recordings of the game's quick games, played by its own test bots (server work/serve.py must run).  python game_record.py <out folder> squares draw pipes merge"""
import sys, asyncio, base64, os, subprocess, shutil; from playwright.async_api import async_playwright
W = 'projects/2026-12-22 game men elSefr/work/'; OUT = sys.argv[1]; js = open(W + 'playgames.js', encoding='utf8').read()
async def one(b, g):
    c = await b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=1.5, has_touch=True); pg = await c.new_page(); F = []; d = f'{OUT}/{g}'; shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    await pg.goto('http://127.0.0.1:8791/index.html'); await pg.wait_for_function('window.GAME', timeout=40000); cdp = await c.new_cdp_session(pg)
    def fr(e): F.append(e['metadata']['timestamp']); open(f'{d}/{len(F):05d}.jpg', 'wb').write(base64.b64decode(e['data'])); asyncio.ensure_future(cdp.send('Page.screencastFrameAck', {'sessionId': e['sessionId']}))
    cdp.on('Page.screencastFrame', fr)
    if g[0] == 'L':      # a level of the journey, played by its bot
        n = g[1:]; n = n if not n.isdigit() else int(n); import json; sv = '\n'.join(open(W + f + '.js', encoding='utf8').read() for f in ('solve', 'solve2', 'solve3')); await pg.evaluate('(()=>{' + sv + '})();null')
        await pg.evaluate(f"(async()=>{{await GAME.setL(0);GAME.save.seen=1;GAME.level({json.dumps(n)})}})()"); await pg.wait_for_timeout(1300); await cdp.send('Page.startScreencast', {'format': 'jpeg', 'quality': 92, 'maxWidth': 585, 'maxHeight': 1266})
        await pg.evaluate(f"Promise.resolve(SOLVE.go({json.dumps(n)})).catch(e=>0);null"); await pg.wait_for_timeout(7500)
    elif g == 'map': await pg.evaluate('GAME.setL(0).then(()=>GAME.toMap())'); await pg.wait_for_timeout(2500); await cdp.send('Page.startScreencast', {'format': 'jpeg', 'quality': 92, 'maxWidth': 585, 'maxHeight': 1266}); await pg.wait_for_timeout(6000)
    else:
        await pg.evaluate(f"GAME.setL(0).then(()=>GAME.play('{g}'))"); await pg.wait_for_timeout(2500); await cdp.send('Page.startScreencast', {'format': 'jpeg', 'quality': 92, 'maxWidth': 585, 'maxHeight': 1266})
        if g == 'quiz':
            await pg.evaluate("[...document.querySelectorAll('.qz .btn')].pop().click()"); await pg.wait_for_timeout(2000)
            for _ in range(3): await pg.evaluate("document.querySelector('.ans button')?.click()"); await pg.wait_for_timeout(1700)
        else: await pg.evaluate('(()=>{' + js + '})();null'); await pg.evaluate(f"(()=>{{try{{const f=window.PG&&PG['{g}'];f&&f()}}catch(e){{}}}})()"); await pg.wait_for_timeout(9000)
    await cdp.send('Page.stopScreencast'); await c.close()
    with open(f'{d}/l.txt', 'w') as h:
        for i, (a, z) in enumerate(zip(F, F[1:] + [F[-1] + .05])): h.write(f"file '{i + 1:05d}.jpg'\nduration {max(.001, z - a):.4f}\n")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-i', f'{d}/l.txt', '-vf', 'fps=30,scale=trunc(iw/2)*2:trunc(ih/2)*2', '-c:v', 'libx264', '-crf', '16', '-g', '15', '-pix_fmt', 'yuv420p', f'{OUT}/game_{g}.mp4']); print(g, len(F), 'frames', round(F[-1] - F[0], 1), 's', flush=True)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel='msedge', headless=True, args=['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist'])
        for g in sys.argv[2:]:
            try: await asyncio.wait_for(one(b, g), 90)
            except Exception as e: print(g, 'ERR', str(e)[:200], flush=True)
        await b.close()
asyncio.run(main())
