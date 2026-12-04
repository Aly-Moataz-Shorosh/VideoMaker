"""Motion-course thumbnails v3 (Aly 2026-12-04 review of v2, sheet review_thumb_notes.md).
ONE template for the trailer + all 25 videos:
  art  = Higgsfield gpt_image_2_6 from REAL references only (his trailer frame + my own layout draft + a real AE screen),
         a new detailed prompt each time, NEVER a generated image as reference (faces drift). No text in the art.
  text = drawn here (exact Arabic) + the REAL program logos from brand/logos-tools (never generated).
  trailer (n = 0): stacked title «كورس / الموشن / جرافيك» + logos + «10 ساعات · ببلاش», and «الإعلان» chalked on the clapperboard slate.
  video n: big topic title + benefit line, big number diamond, the series timeline with the playhead on n.
HTML -> headless Chrome screenshot -> 1280x720 JPG.
Usage: python -X utf8 make_thumb.py <art.png> <out.jpg> <n> "<title>" (title "-" = strip only, text already in the art) "<line 2>" [slate x,y,w,h for the trailer] [lesson programs: after-effects,photoshop,...]"""
import pathlib, re, subprocess, sys
VM = pathlib.Path(__file__).resolve().parents[3]
CHROME = VM / "motion-library/node_modules/.remotion/chrome-headless-shell/win64/chrome-headless-shell-win64/chrome-headless-shell.exe"
FONT = (VM / "motion-library/public/fonts/Cairo.ttf").as_uri(); MONT = (VM / "motion-library/public/fonts/Montserrat.ttf").as_uri()
LOGO = lambda k: (VM / f"brand/logos-tools/{k}.svg").as_uri()
art, out, n, l1 = pathlib.Path(sys.argv[1]).resolve(), pathlib.Path(sys.argv[2]).resolve(), int(sys.argv[3]), sys.argv[4]
l2 = sys.argv[5] if len(sys.argv) > 5 else ''
slate = [int(v) for v in sys.argv[6].split(',')] if len(sys.argv) > 6 else [440, 380, 340, 170]
# every Latin run = one isolated LTR block (else «الـ Graph Editor» flips to «Graph الـ»); Arabic prefix «الـ» glued to it, no wrap inside
mx = lambda t: re.sub(r'((?:الـ\s?)?[A-Za-z0-9][A-Za-z0-9 .&+/\-]*[A-Za-z0-9]|(?:الـ\s?)?[A-Za-z0-9])',
                      lambda m: '<span class="en">' + m.group(1) + '</span>', t)
N = 25; X0, X1 = 70, 1210   # series timeline: diamond 1 .. 25 (AE timeline runs left -> right)
dx = lambda i: X0 + (X1 - X0) * (i - 1) / (N - 1)
BOXW = 520   # text block width; measured Cairo Black ~0.64 em per Arabic char, ~0.45 per Latin char/space
est = lambda t, ar, la: sum(la if c.isascii() else ar for c in t)

ticks = ''.join(f'<div class="tk" style="left:{X0 + (X1 - X0) * k / 48:.1f}px;height:{10 if k % 2 else 16}px"></div>' for k in range(49))
dias = ''
for i in range(1, N + 1):
    cur = i == n; s = 34 if cur else 15
    dias += (f'<div class="dm{" cur" if cur else (" done" if i < n else "")}" style="left:{dx(i) - s / 2:.1f}px;top:{682 - s / 2:.1f}px;'
             f'width:{s}px;height:{s}px"></div>')
ph = dx(n) if n else X0 - 30
logos = ''.join(f'<img class="lg" src="{LOGO(k)}">' for k in ('after-effects', 'photoshop', 'illustrator'))

if n == 0:   # TRAILER
    sx, sy, sw, sh = slate
    after = ''
    body = f"""<div class="t">
  <div class="k1">كورس</div><div class="k2">الموشن</div><div class="k3">جرافيك</div></div>
<div class="row"><div class="chip">{mx("10 ساعات · ببلاش")}</div>{logos}</div>
<div class="slate" style="left:{sx}px;top:{sy}px;width:{sw}px;height:{sh}px"><span>الإعلان</span></div>"""
else:        # VIDEO n
    prog = sys.argv[7].split(',') if len(sys.argv) > 7 else ['after-effects']   # the program(s) this lesson uses
    fs1 = int(min(96, BOXW / est(l1, 0.64, 0.45))); fs2 = int(min(38, (BOXW - 175) / max(est(l2, 0.52, 0.40), 1)))
    # 2 lines only (the topic picture starts right under them): [فيديو n] + benefit line, then the topic name big
    body = f"""<div class="t"><div class="prow"><span class="vn">فيديو {n}</span><span class="e2" style="font-size:{fs2}px">{mx(l2)}</span></div>
  <div class="e1" style="font-size:{fs1}px">{mx(l1)}</div></div>
<div class="plg">{''.join(f'<img class="lg" src="{LOGO(k)}">' for k in prog)}</div>"""
    after = f'<div class="lab" style="left:{min(max(ph - 75, 10), 1120)}px">فيديو {n} من {N}</div>'
if l1 == '-':   # v4 (Aly 2026-12-04 «خليه هو اللي يعملها»): Higgsfield writes ALL the text + logos in the art; we only add the series strip
    body = ''   # v5 (Aly «حط رقم الحلقة هنا بدل ما تكتبها فوق»): the episode number sits IN the current keyframe on the strip
    after = (f'<div class="numk" style="left:{dx(n) - 44:.1f}px"><span>{n}</span></div>' if n else '')
html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Cairo;src:url('{FONT}');font-weight:200 1000}}
@font-face{{font-family:Mont;src:url('{MONT}');font-weight:100 900}}
html,body{{margin:0;width:1280px;height:720px;overflow:hidden;font-family:Cairo}}
.art{{position:absolute;inset:0;width:1280px;height:720px;object-fit:cover}}
.en{{direction:rtl;unicode-bidi:isolate;white-space:nowrap;display:inline-block}}
.t{{position:absolute;left:{18 if n == 0 else 40}px;width:{BOXW}px;top:{8 if n == 0 else 2}px;text-align:right;direction:rtl}}
.k1{{font-weight:900;font-size:56px;line-height:1;color:#fff;-webkit-text-stroke:7px #12051f;paint-order:stroke fill;margin-right:6px}}
.k2,.k3{{font-weight:1000;font-size:122px;line-height:.95;white-space:nowrap;-webkit-text-stroke:10px #12051f;paint-order:stroke fill}}
.k2{{color:#ffd23f;text-shadow:0 8px 0 #12051f,0 0 40px rgba(255,140,0,.75)}}
.k3{{color:#fff;text-shadow:0 8px 0 #12051f,0 0 40px rgba(255,47,176,.8)}}
.row{{position:absolute;left:18px;top:350px;width:412px;height:58px;display:flex;flex-direction:row-reverse;align-items:center;gap:10px}}
.chip{{direction:rtl;background:#ffd23f;color:#12051f;font-weight:1000;font-size:26px;padding:0 16px 4px;border-radius:12px;border:3px solid #12051f;white-space:nowrap;box-shadow:0 5px 0 #12051f}}
.lg{{width:46px;height:46px;border-radius:10px;box-shadow:0 0 0 3px #12051f,0 5px 0 3px #12051f}}
.slate{{position:absolute;display:flex;align-items:center;justify-content:center}}
.slate span{{font-weight:1000;font-size:96px;color:#f4f1e8;opacity:.93;letter-spacing:1px;text-shadow:0 0 2px #fff,0 0 22px rgba(255,210,63,.55);transform:rotate(-2deg)}}
.prow{{display:flex;flex-direction:row;direction:rtl;align-items:center;gap:12px;white-space:nowrap}}
.plg{{position:absolute;left:18px;top:598px;display:flex;gap:8px}}
.vn{{white-space:nowrap;background:#e8283c;color:#fff;font-weight:1000;font-size:30px;padding:0 14px 5px;border-radius:12px;border:3px solid #fff;box-shadow:0 5px 0 #12051f}}
.pill{{display:inline-block;background:#ffd23f;color:#12051f;font-weight:1000;font-size:26px;padding:0 16px 4px;border-radius:12px;border:3px solid #12051f}}
.e1{{font-weight:1000;line-height:1.05;color:#ffd23f;white-space:nowrap;margin-top:4px;-webkit-text-stroke:9px #12051f;paint-order:stroke fill;text-shadow:0 7px 0 #12051f,0 0 34px rgba(255,140,0,.7)}}
.e2{{font-weight:900;line-height:1.15;color:#fff;white-space:nowrap;-webkit-text-stroke:6px #12051f;paint-order:stroke fill;text-shadow:0 5px 0 #12051f}}
.strip{{position:absolute;left:0;right:0;top:590px;height:130px;background:linear-gradient(180deg,rgba(10,6,36,0),rgba(10,6,36,.97) 42%)}}
.rail{{position:absolute;left:{X0}px;width:{X1 - X0}px;top:681px;height:3px;background:rgba(153,153,255,.45)}}
.tk{{position:absolute;top:651px;width:2px;background:rgba(153,153,255,.5)}}
.dm{{position:absolute;transform:rotate(45deg);border:3px solid #ffd23f;background:#0a0624;box-sizing:border-box}}
.dm.done{{background:#ffd23f}}
.dm.cur{{background:#ffd23f;border:4px solid #fff;box-shadow:0 0 18px #ffd23f,0 0 40px rgba(255,210,63,.6)}}
.ph{{position:absolute;left:{ph - 2}px;top:{644 if n else 600}px;width:4px;height:{76 if n else 120}px;background:#2d8ceb;box-shadow:0 0 10px #2d8ceb}}
.ph:before{{content:'';position:absolute;left:-11px;top:-4px;border-left:13px solid transparent;border-right:13px solid transparent;border-top:18px solid #2d8ceb}}
.lab{{position:absolute;top:612px;width:150px;white-space:nowrap;text-align:center;direction:rtl;font-weight:900;font-size:22px;color:#fff;-webkit-text-stroke:4px #0a0624;paint-order:stroke fill}}
.numk{{position:absolute;top:638px;width:88px;height:88px}}
.numk:before{{content:'';position:absolute;inset:16px;transform:rotate(45deg);background:#ffd23f;border:5px solid #fff;box-shadow:0 0 22px #ffd23f,0 0 46px rgba(255,210,63,.7)}}
.numk span{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-family:Mont;font-weight:900;font-size:30px;color:#12051f}}
.num{{position:absolute;top:480px;width:120px;height:120px}}
.num:before{{content:'';position:absolute;inset:18px;transform:rotate(45deg);background:#ffd23f;border:6px solid #fff;box-shadow:0 0 34px rgba(255,210,63,.9)}}
.num span{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-family:Mont;font-weight:900;font-size:46px;color:#12051f}}
</style></head><body><img class="art" src="{art.as_uri()}">
{body}
<div class="strip"></div>{ticks}<div class="rail"></div>{dias}<div class="ph"></div>{after}
</body></html>"""
tmp = out.with_suffix('.html'); tmp.write_text(html, encoding='utf-8')
png = out.with_suffix('.png')
subprocess.run([str(CHROME), '--headless', '--disable-gpu', '--allow-file-access-from-files', '--hide-scrollbars', '--window-size=1280,720',
                f'--screenshot={png}', tmp.as_uri()], capture_output=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(png), '-q:v', '2', str(out)]); png.unlink(); tmp.unlink()
print('thumb', out)
