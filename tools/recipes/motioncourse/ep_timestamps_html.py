"""Timestamps of the 25 course videos in one HTML page (Aly 2026-12-04 «give me the time stamps for each episode in html file»).
Per video: cut from / to in the full 9:58:44 file (start 0.5 s before the first word), length, first sentence heard,
and the chapters inside the video (relative to its own 0:00) ready to paste into YouTube.
Usage: python -X utf8 ep_timestamps_html.py <project dir>"""
import html, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from episodes import STARTS, END, chapters, length, mmss

P = pathlib.Path(sys.argv[1])
split = json.load(open(P / 'work/claude_teaser/topic_split.json', encoding='utf-8'))


def hms(s):
    s = max(0, s); return '%d:%02d:%02d.%d' % (s // 3600, s % 3600 // 60, int(s % 60), int(round(s * 10)) % 10)


cards = []
for o in split:
    v = o['n']; a = STARTS[v] - 0.5 if v > 1 else 0; b = (STARTS[v + 1] - 0.5) if v < 25 else END
    ch = chapters(v)
    yt = '\n'.join(f'{t} {lab}' for t, lab in ch)
    rows = ''.join(f'<tr><td class="t">{t}</td><td>{html.escape(lab)}</td></tr>' for t, lab in ch)
    cards.append(f"""<section><h2><span class="n">{v}</span>{html.escape(o['title'])}</h2>
<div class="cut"><div><b>من</b><code>{hms(a)}</code></div><div><b>لحد</b><code>{hms(b)}</code></div>
<div><b>المدة</b><code>{mmss(length(v))}</code></div></div>
<p class="first">أول جملة: {html.escape(o['first'])}</p>
<table>{rows}</table>
<button onclick="navigator.clipboard.writeText(this.nextElementSibling.textContent);this.textContent='اتنسخ ✓'">انسخ الـ chapters</button><pre hidden>{html.escape(yt)}</pre>
</section>""")

page = f"""<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>توقيتات فيديوهات كورس الموشن</title>
<style>body{{font-family:Cairo,Segoe UI,Tahoma,sans-serif;background:#f4f2ee;color:#222;max-width:900px;margin:30px auto;padding:0 16px}}
h1{{font-size:26px}} .note{{background:#fff;border-right:4px solid #2d8ceb;padding:10px 14px;line-height:1.8}}
section{{background:#fff;border-radius:12px;padding:14px 18px;margin:14px 0;box-shadow:0 1px 4px #0001}}
h2{{font-size:20px;margin:0 0 10px}} .n{{display:inline-block;background:#ffd23f;border-radius:8px;padding:0 10px;margin-left:10px}}
.cut{{display:flex;gap:24px;flex-wrap:wrap}} .cut b{{margin-left:8px;color:#666;font-weight:600}}
code{{direction:ltr;unicode-bidi:isolate;font-size:17px;background:#eef3fb;padding:2px 8px;border-radius:6px}}
.first{{color:#555;margin:10px 0}} table{{border-collapse:collapse;margin:6px 0}} td{{padding:3px 10px;border-bottom:1px solid #eee}}
td.t{{direction:ltr;font-family:Consolas,monospace;color:#2d8ceb}} button{{font-family:inherit;margin-top:8px;padding:4px 12px;cursor:pointer}}</style></head><body>
<h1>توقيتات الـ 25 فيديو (كورس الموشن جرافيك)</h1>
<div class="note"><b>من / لحد</b> = مكان القطع في الملف الكامل (9:58:44)، قبل أول كلمة بنص ثانية. نهاية كل فيديو = بداية اللي بعده.<br>
<b>الجدول</b> = الـ chapters جوه الفيديو نفسه (من 0:00 بتاعه) تتحط في وصف يوتيوب. بدايات الفيديوهات مظبوطة بالثانية من الـ transcript،
وباقي المواضيع من سطر الـ transcript اللي بيبدأ فيه الموضوع (لو مش لاقي سطر واضح: أقرب دقيقة). يوتيوب بيعمل chapters لو فيه 3 أو أكتر.</div>
{''.join(cards)}
</body></html>"""
out = P / 'توقيتات_الفيديوهات.html'; out.write_text(page, encoding='utf-8'); print(out)
