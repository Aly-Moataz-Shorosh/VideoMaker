"""Motion-course thumbnails (Aly 2026-12-04: «thumbnail للإعلان… وهنستخدمه نعمل الـ thumbnail للـ 25 فيديو… catchy, remembered, different»).
ONE template for the trailer + all 25 videos:
  art  = Higgsfield gpt_image_2_6 (his real face as reference, the course BEE on a golden motion path with keyframe diamonds, AE indigo),
         generated with the top-left text area + bottom strip EMPTY (no text in the art);
  text = drawn here (exact Arabic): small brand pill, big title, and the series TIMELINE at the bottom = 25 keyframe diamonds,
         the playhead on this video's diamond (trailer = playhead at 0).
HTML -> headless Chrome screenshot -> 1280x720 JPG.
Usage: python -X utf8 make_thumb.py <art.png> <out.jpg> <n: 0 = trailer> "<title line 1>" ["<title line 2>"]"""
import pathlib, subprocess, sys
VM = pathlib.Path(__file__).resolve().parents[3]
CHROME = VM / "motion-library/node_modules/.remotion/chrome-headless-shell/win64/chrome-headless-shell-win64/chrome-headless-shell.exe"
FONT = (VM / "motion-library/public/fonts/Cairo.ttf").as_uri(); MONT = (VM / "motion-library/public/fonts/Montserrat.ttf").as_uri()
art, out, n, l1 = pathlib.Path(sys.argv[1]).resolve(), pathlib.Path(sys.argv[2]).resolve(), int(sys.argv[3]), sys.argv[4]
l2 = sys.argv[5] if len(sys.argv) > 5 else ''
import re
# every Latin run = one isolated LTR block (else «الـ Graph Editor» flips to «Graph الـ»); Arabic prefix «الـ» glued to it, no wrap inside
mx = lambda t: re.sub(r'((?:الـ\s?)?[A-Za-z0-9][A-Za-z0-9 .&+/\-]*[A-Za-z0-9]|(?:الـ\s?)?[A-Za-z0-9])',
                      lambda m: '<span class="en">' + m.group(1) + '</span>', t)
N = 25; X0, X1 = 70, 1210   # timeline: diamond 1 .. 25 (AE timeline runs left -> right)


def dx(i):
    return X0 + (X1 - X0) * (i - 1) / (N - 1)


ticks = ''.join(f'<div class="tk" style="left:{X0 + (X1 - X0) * k / 48:.1f}px;height:{10 if k % 2 else 16}px"></div>' for k in range(49))
dias = ''
for i in range(1, N + 1):
    cur = i == n
    s = 34 if cur else 15
    dias += (f'<div class="dm{" cur" if cur else (" done" if i < n else "")}" style="left:{dx(i) - s / 2:.1f}px;top:{682 - s / 2:.1f}px;'
             f'width:{s}px;height:{s}px"></div>')
ph = dx(n) if n else X0 - 30
num = f'<div class="num"><span>{n:02d}</span></div>' if n else ''   # trailer: the «الإعلان» badge sits beside the pill (bottom-left = the path's first keyframe)
lab = (f'<div class="lab" style="left:{min(max(ph - 70, 10), 1130)}px">فيديو {n} من {N}</div>' if n else
       '')
BOXW = 545   # text block width (34 .. 585), measured on renders: Cairo Black ~0.64 em per Arabic char, ~0.45 per Latin char/space
est = lambda t, ar, la: sum(la if c.isascii() else ar for c in t)
fs1 = int(min(100, BOXW / est(l1, 0.64, 0.45)))
fs2 = int(min(48, BOXW / max(est(l2, 0.52, 0.40), 1)))
html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Cairo;src:url('{FONT}');font-weight:200 1000}}
@font-face{{font-family:Mont;src:url('{MONT}');font-weight:100 900}}
html,body{{margin:0;width:1280px;height:720px;overflow:hidden;font-family:Cairo}}
.art{{position:absolute;inset:0;width:1280px;height:720px;object-fit:cover}}
.t{{position:absolute;right:{1280 - 585}px;left:34px;top:22px;text-align:right;direction:rtl}}
.pill{{display:inline-flex;align-items:center;gap:10px;background:#ffd23f;color:#120a3a;font-weight:900;font-size:27px;padding:2px 18px 4px;border-radius:40px}}
.pill i{{width:14px;height:14px;background:#120a3a;transform:rotate(45deg);display:inline-block}}
.l1{{font-weight:1000;font-size:{fs1}px;line-height:1.08;color:#ffd23f;margin-top:4px;white-space:nowrap;
  -webkit-text-stroke:7px #0a0624;paint-order:stroke fill;text-shadow:0 8px 0 #0a0624,0 12px 30px rgba(0,0,0,.7)}}
.l2{{font-weight:900;font-size:{fs2}px;line-height:1.15;color:#fff;white-space:nowrap;-webkit-text-stroke:6px #0a0624;paint-order:stroke fill;text-shadow:0 6px 0 #0a0624}}
.en{{direction:rtl;unicode-bidi:isolate;white-space:nowrap;display:inline-block}}
.strip{{position:absolute;left:0;right:0;top:590px;height:130px;background:linear-gradient(180deg,rgba(10,6,36,0),rgba(10,6,36,.97) 42%)}}
.rail{{position:absolute;left:{X0}px;width:{X1 - X0}px;top:681px;height:3px;background:rgba(153,153,255,.45)}}
.tk{{position:absolute;top:651px;width:2px;background:rgba(153,153,255,.5)}}
.dm{{position:absolute;transform:rotate(45deg);border:3px solid #ffd23f;background:#0a0624;box-sizing:border-box}}
.dm.done{{background:#ffd23f}}
.dm.cur{{background:#ffd23f;border:4px solid #fff;box-shadow:0 0 18px #ffd23f,0 0 40px rgba(255,210,63,.6)}}
.ph{{position:absolute;left:{ph - 2}px;top:{644 if n else 600}px;width:4px;height:{76 if n else 120}px;background:#2d8ceb;box-shadow:0 0 10px #2d8ceb}}
.ph:before{{content:'';position:absolute;left:-11px;top:-4px;border-left:13px solid transparent;border-right:13px solid transparent;border-top:18px solid #2d8ceb}}
.lab{{position:absolute;top:612px;width:150px;white-space:nowrap;text-align:center;direction:rtl;font-weight:900;font-size:22px;color:#fff;-webkit-text-stroke:4px #0a0624;paint-order:stroke fill}}
.num{{position:absolute;left:{min(max(dx(n) - 48, 8), 1176) if n else 0}px;top:520px;width:96px;height:96px}}
.num:before{{content:'';position:absolute;inset:14px;transform:rotate(45deg);background:#ffd23f;border:5px solid #fff;box-shadow:0 0 30px rgba(255,210,63,.8)}}
.num span{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-family:Mont;font-weight:900;font-size:34px;color:#120a3a}}
.tr{{display:inline-flex;align-items:center;gap:12px;background:#e8283c;color:#fff;font-weight:1000;font-size:40px;padding:0 22px 6px;border-radius:14px;border:4px solid #fff;box-shadow:0 6px 0 #0a0624,0 0 30px rgba(232,40,60,.6)}}
.tr b{{font-size:26px;padding-top:6px}}
</style></head><body><img class="art" src="{art.as_uri()}">
<div class="t">{'<div class="pill"><i></i>كورس الموشن جرافيك · مجاني</div>' if n else '<div class="tr"><b>▶</b>إعلان الكورس</div>'}<div class="l1">{mx(l1)}</div>{f'<div class="l2">{mx(l2)}</div>' if l2 else ''}</div>
<div class="strip"></div>{ticks}<div class="rail"></div>{dias}<div class="ph"></div>{lab}{num}
</body></html>"""
tmp = out.with_suffix('.html'); tmp.write_text(html, encoding='utf-8')
png = out.with_suffix('.png')
subprocess.run([str(CHROME), '--headless', '--disable-gpu', '--allow-file-access-from-files', '--hide-scrollbars', '--window-size=1280,720',
                f'--screenshot={png}', tmp.as_uri()], capture_output=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(png), '-q:v', '2', str(out)]); png.unlink(); tmp.unlink()
print('thumb', out)
