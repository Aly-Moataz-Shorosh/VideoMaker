"""Layout draft for the motion-course CLOSING video (Aly 2026-12-05), same template as the 25 episodes (ep_drafts.py):
soft blurred grey blob LEFT (him, no hard shape = no door frame), white line + logos + gold title top RIGHT, topic panel right-middle,
and the series strip with ALL 25 keyframes done (small gold) + one big gold FINISH keyframe with a check mark at the end of the rail.
Usage: python -X utf8 closing_draft.py <out.jpg>"""
import pathlib, subprocess, sys
VM = pathlib.Path(__file__).resolve().parents[3]
CHROME = VM / "motion-library/node_modules/.remotion/chrome-headless-shell/win64/chrome-headless-shell-win64/chrome-headless-shell.exe"
FONT = (VM / "motion-library/public/fonts/Cairo.ttf").as_uri(); MONT = (VM / "motion-library/public/fonts/Montserrat.ttf").as_uri()
out = pathlib.Path(sys.argv[1]).resolve()
WHITE, GOLD = 'خلصت الكورس؟', 'الخطوة الجاية'
N, X0, X1, XF = 25, 70, 1130, 1212          # 25 small done keyframes on 70..1130, the finish keyframe at 1212
dx = lambda i: X0 + (X1 - X0) * (i - 1) / (N - 1)
dias = ''.join(f'<div class="dm" style="left:{dx(i) - 7.5:.1f}px;top:{682 - 7.5}px"></div>' for i in range(1, N + 1))
ticks = ''.join(f'<div class="tk" style="left:{X0 + (XF - X0) * k / 50:.1f}px;height:{10 if k % 2 else 16}px"></div>' for k in range(51))
page = f"""<!doctype html><html><head><meta charset="utf-8"><style>@font-face{{font-family:Cairo;src:url('{FONT}');font-weight:200 1000}}
@font-face{{font-family:Mont;src:url('{MONT}');font-weight:100 900}}
body{{margin:0;width:1280px;height:720px;overflow:hidden;background:#1b1b22;font-family:Cairo;position:relative;white-space:nowrap}}
.a{{position:absolute}}
.ic{{width:80px;height:80px;border-radius:16px;display:flex;align-items:center;justify-content:center;font-family:Mont;font-weight:900;color:#fff}}
.rail{{position:absolute;left:{X0}px;width:{XF - X0}px;top:681px;height:3px;background:rgba(153,153,255,.45)}}
.tk{{position:absolute;top:651px;width:2px;background:rgba(153,153,255,.5)}}
.dm{{position:absolute;width:15px;height:15px;transform:rotate(45deg);background:#ffd23f;border:3px solid #ffd23f;box-sizing:border-box}}
.fin{{position:absolute;left:{XF - 44}px;top:638px;width:88px;height:88px}}
.fin:before{{content:'';position:absolute;inset:16px;transform:rotate(45deg);background:#ffd23f;border:5px solid #fff;box-shadow:0 0 22px #ffd23f,0 0 46px rgba(255,210,63,.7)}}
.fin span{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-family:Mont;font-weight:900;font-size:34px;color:#12051f}}
.ph{{position:absolute;left:{XF - 2}px;top:600px;width:4px;height:40px;background:#2d8ceb;box-shadow:0 0 10px #2d8ceb}}
.ph:before{{content:'';position:absolute;left:-11px;top:-4px;border-left:13px solid transparent;border-right:13px solid transparent;border-top:18px solid #2d8ceb}}
</style></head><body>
<div class="a" style="left:0;top:0;width:1280px;height:26px;background:#2a2a33"></div>
<div class="a" style="left:650px;top:8px;width:610px;direction:rtl;text-align:right">
<div style="display:flex;gap:14px;align-items:center;direction:rtl"><span style="color:#fff;font-weight:900;font-size:40px">{WHITE}</span>
<div class="ic" style="background:#1769ff;font-size:34px">Bē</div><div class="ic" style="background:#1877f2;font-size:52px">f</div></div>
<div style="font-weight:1000;font-size:76px;line-height:1.15;color:#ffd23f">{GOLD}</div></div>
<div class="a" style="left:560px;top:262px;width:660px;height:310px;background:#14142a;border:4px solid #2d8ceb"></div>
<div class="a" style="left:-40px;top:70px;width:500px;height:560px;background:#555;border-radius:50%;filter:blur(28px)"></div>
<div class="a" style="left:0;top:605px;width:1280px;height:115px;background:#0a0624"></div>
{ticks}<div class="rail"></div>{dias}<div class="fin"><span>✓</span></div><div class="ph"></div>
</body></html>"""
h = out.with_suffix('.html'); h.write_text(page, encoding='utf-8'); png = out.with_suffix('.png')
subprocess.run([str(CHROME), '--headless', '--disable-gpu', '--allow-file-access-from-files', '--hide-scrollbars',
                '--window-size=1280,720', f'--screenshot={png}', h.as_uri()], capture_output=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(png), '-q:v', '2', str(out)]); png.unlink(); h.unlink()
print('draft', out)
