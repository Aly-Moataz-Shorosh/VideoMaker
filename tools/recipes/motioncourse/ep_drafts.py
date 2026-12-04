"""Layout drafts (my own drawing = the Higgsfield layout reference) for the course video thumbnails, same layout as the approved
video 10 v7 left1: soft blurred grey blob = where the man sits LEFT (NO hard-edged arch: Higgsfield copied it as a door frame, Aly 2026-12-04 «مش اللي فيه الباب»), white line + program logos and the big gold title top RIGHT, the topic panel right-middle,
no bee blob (Higgsfield pasted it as a yellow ellipse). Then make_thumb.py <draft> <out> n "-" adds the series strip with n.
Usage: python -X utf8 ep_drafts.py <out dir> [n ...]"""
import pathlib, subprocess, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from episodes import EP
VM = pathlib.Path(__file__).resolve().parents[3]
CHROME = VM / "motion-library/node_modules/.remotion/chrome-headless-shell/win64/chrome-headless-shell-win64/chrome-headless-shell.exe"
FONT = (VM / "motion-library/public/fonts/Cairo.ttf").as_uri()
LOGO = lambda k: (VM / f"brand/logos-tools/{k}.svg").as_uri()
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
ns = [int(a) for a in sys.argv[2:]] or [n for n in EP if EP[n]]
est = lambda t, ar, la: sum(la if c.isascii() else ar for c in t)
for n in ns:
    white, gold, progs = EP[n][:3]
    fw = int(min(40, 470 / est(white, 0.55, 0.5)))          # white line + logos share 570 px
    fg = int(min(76, 570 / est(gold, 0.62, 0.58)))
    logos = ''.join(f'<img src="{LOGO(k)}" width="80" height="80">' for k in progs)
    page = f"""<!doctype html><html><head><meta charset="utf-8"><style>@font-face{{font-family:Cairo;src:url('{FONT}');font-weight:200 1000}}
body{{margin:0;width:1280px;height:720px;overflow:hidden;background:#1b1b22;font-family:Cairo;position:relative}}
.a{{position:absolute}}</style></head><body style="white-space:nowrap">
<div class="a" style="left:0;top:0;width:1280px;height:26px;background:#2a2a33"></div>
<div class="a" style="left:650px;top:8px;width:610px;direction:rtl;text-align:right">
<div style="display:flex;gap:14px;align-items:center;direction:rtl"><span style="color:#fff;font-weight:900;font-size:{fw}px">{white}</span>{logos}</div>
<div style="font-weight:1000;font-size:{fg}px;line-height:1.15;color:#ffd23f"><span style="unicode-bidi:isolate;direction:rtl">{gold}</span></div></div>
<div class="a" style="left:560px;top:262px;width:660px;height:310px;background:#14142a;border:4px solid #2d8ceb"></div>
<div class="a" style="left:-40px;top:70px;width:500px;height:560px;background:#555;border-radius:50%;filter:blur(28px)"></div>
<div class="a" style="left:0;top:605px;width:1280px;height:115px;background:#0a0624"></div>
</body></html>"""
    h = out / f'lay_{n:02d}.html'; h.write_text(page, encoding='utf-8'); base = out / f'lay_{n:02d}.png'
    subprocess.run([str(CHROME), '--headless', '--disable-gpu', '--allow-file-access-from-files', '--hide-scrollbars',
                    '--window-size=1280,720', f'--screenshot={base}', h.as_uri()], capture_output=True)
    subprocess.run([sys.executable, '-X', 'utf8', str(pathlib.Path(__file__).parent / 'make_thumb.py'), str(base),
                    str(out / f'draft_{n:02d}.jpg'), str(n), '-'], capture_output=True)
    print(n, fw, fg, (out / f'draft_{n:02d}.jpg').exists())
