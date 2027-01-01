"""See what a YouTube video really SHOWS, from start to end, without downloading it: one sheet of its own storyboard pictures with their times.
python tools/yt_board.py <work folder> out.jpg id id id@60-120 …   (id@from-to = only these seconds, closer). Info + licence go to <work folder>/info/<id>.json
A picture is not enough: read what is SAID too (yt-dlp --write-auto-subs --sub-format json3): 2026-12/2027-01 a nice spark turned out to be a plasma globe that, in the owner's words, charged nothing.
Keep it slow: 3 at a time, everything cached. After ~250 requests in an hour YouTube answers 429 / «confirm you're not a bot»: STOP, work with the saved sheets, never go around it."""
import sys, io, json, os, subprocess, urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont
sys.stdout.reconfigure(encoding="utf8")
F = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 15); W, H, COL = 190, 107, 10; MAXN = 30
def info(i):
    f = f"info/{i}.json"
    if not os.path.exists(f):
        r = subprocess.run([sys.executable, "-m", "yt_dlp", "--js-runtimes", "node", "-J", "--no-playlist", f"https://www.youtube.com/watch?v={i}"], capture_output=True, timeout=80)
        try: d = json.loads(r.stdout)
        except Exception: d = None
        if not d:
            r = subprocess.run([sys.executable, "-m", "yt_dlp", "--js-runtimes", "node", "--extractor-args", "youtube:player_client=web_embedded", "--ignore-no-formats-error", "-J", "--no-playlist", f"https://www.youtube.com/watch?v={i}"], capture_output=True, timeout=80)
            try: d = json.loads(r.stdout)
            except Exception: d = None
        if not d: return {"id": i, "err": "ERR " + r.stderr[-260:].decode("utf8", "replace")}
        json.dump({k: d.get(k) for k in ("id", "title", "channel", "duration", "license", "upload_date", "description", "view_count", "age_limit")} | {"sb": [x for x in d["formats"] if x["format_id"].startswith("sb")], "subs": list((d.get("automatic_captions") or {}).keys())[:1]}, open(f, "w", encoding="utf8"), ensure_ascii=False)
    return json.load(open(f, encoding="utf8"))
def row(i):
    d = info(i)
    if "err" in d: return i, d["err"], None
    S = [x for x in d["sb"] if x["format_id"] in ("sb0", "sb1")]; s = max(S, key=lambda x: x["width"]) if S else None; cells = []
    if s:
        t0 = 0; r, c, w, h = s["rows"], s["columns"], s["width"], s["height"]
        for fr in s["fragments"]:
            try: im = Image.open(io.BytesIO(urllib.request.urlopen(fr["url"], timeout=25).read())).convert("RGB")
            except Exception: t0 += fr["duration"]; continue
            n = max(1, min(r * c, round(fr["duration"] * s["fps"]))); 
            for k in range(n):
                x, y = k % c * w, k // c * h
                if y + h <= im.height: cells.append((t0 + k / s["fps"], im.crop((x, y, x + w, y + h)).resize((W, H))))
            t0 += fr["duration"]
    a, b = RANGE.get(i, (0, 1e9)); cells = [x for x in cells if a <= x[0] <= b]
    st = max(1, -(-len(cells) // MAXN)); cells = cells[::st]
    R = -(-len(cells) // COL) or 1; P = Image.new("RGB", (W * COL, 22 + R * H), "white"); g = ImageDraw.Draw(P)
    g.text((4, 2), f"{i}  {d['title'][:90]}  | {d['channel']} | {d['duration']}s | {'CC' if d['license'] else ''}", fill="black", font=F)
    for k, (t, im) in enumerate(cells):
        x, y = k % COL * W, 22 + k // COL * H; P.paste(im, (x, y)); g.rectangle((x, y, x + 42, y + 17), fill="black"); g.text((x + 3, y), f"{int(t)//60}:{int(t)%60:02d}", fill="yellow", font=F)
    return i, f"{d['title'][:80]} | {d['channel']} | {d['duration']}s | lic={d['license']} | {d['upload_date']}", P
os.makedirs(os.path.join(sys.argv[1], "info"), exist_ok=True); os.chdir(sys.argv[1]); out, ids = sys.argv[2], sys.argv[3:]; RANGE = {}
for k, x in enumerate(ids):
    if "@" in x: v, t = x.split("@"); RANGE[v] = tuple(map(float, t.split("-"))); ids[k] = v
with ThreadPoolExecutor(3) as ex: R = list(ex.map(row, ids))
for i, t, _ in R: print(i, t)
P = [p for *_, p in R if p]; S = Image.new("RGB", (W * COL, sum(p.height for p in P)), "white"); y = 0
for p in P: S.paste(p, (0, y)); y += p.height
S.save(out, quality=82); print(S.size)
