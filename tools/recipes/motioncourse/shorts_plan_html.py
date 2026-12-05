"""Shorts plan of the motion course as ONE page where Aly unticks what he doesn't want (Aly 2026-12-05
«اعملي فايل html يوضحلي الدنيا اكتر و انا اعملك select على اللي مش عايزه»).
Reads the table in <project>/خطة_الشورتس.md + the episode links file, writes <project>/خطة_الشورتس.html.
Page: one block per episode (thumbnail, date, link), a card per short (tick = keep, note box), live counts (kept, A/B/C %,
minutes), quick buttons (drop the ★ ones, keep all, filter by type), choices saved in the browser, and a button that copies
the result as text to paste back to Claude.
Usage: python -X utf8 shorts_plan_html.py <project dir> <links txt>"""
import html, json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from episodes import STARTS

P = pathlib.Path(sys.argv[1])
LINKS = pathlib.Path(sys.argv[2])
split = {o['n']: o for o in json.load(open(P / 'work/claude_teaser/topic_split.json', encoding='utf-8'))}

# episode links + dates from Aly's notepad: blocks "N\nurl\n[scheduled to:]\ndate"
links = {}
for blk in re.split(r'\n-{3,}\s*\n', LINKS.read_text(encoding='utf-8')):
    L = [x.strip() for x in blk.strip().splitlines() if x.strip()]
    if len(L) < 2: continue
    key = 26 if L[0].lower().startswith('closing') else int(L[0])
    date = ' '.join(x for x in L[2:] if not x.lower().startswith('shecudled'))
    links[key] = (L[1], date)


def secs(t):
    p = [int(x) for x in t.strip().split(':')]
    return p[0] * 3600 + p[1] * 60 if len(p) == 2 else p[0] * 3600 + p[1] * 60 + p[2]


def mmss(s):
    s = max(0, int(s)); return f'{s // 60}:{s % 60:02d}'


rows = []
for line in (P / 'خطة_الشورتس.md').read_text(encoding='utf-8').splitlines():
    c = [x.strip() for x in line.strip().strip('|').split('|')]
    if len(c) != 8 or not re.match(r'^(\d\d★?|–)$', c[0]): continue
    num, ep, title, rng, typ, hook, mot, ln = c
    dropped = title.startswith('~~')
    v = 26 if ep == 'ختامي' else int(ep)
    rel = ''
    m = re.match(r'([\d:]+)\s*–\s*([\d:]+)', rng)
    if m and v <= 25:
        rel = f'{mmss(secs(m[1]) - STARTS[v])} – {mmss(secs(m[2]) - STARTS[v])}'
    rows.append(dict(id=num.replace('★', ''), star='★' in num, v=v, title=title.strip('~'), rng=rng, rel=rel,
                     typ=typ.split()[0] if typ not in ('—', '') else '', fmt=' '.join(typ.split()[1:]), hook=hook,
                     motion=int(mot) if mot.isdigit() else 0, sec=int(re.sub(r'\D', '', ln) or 0), dropped=dropped))

eps = []
for v in sorted({r['v'] for r in rows}):
    title = split[v]['title'] if v in split else 'الحلقة الختامية'
    url, date = links.get(v, ('', ''))
    thumb = f'output/episodes/uploaded/video_{v:02d}.jpg' if v <= 25 else 'output/episodes/video_26_closing.jpg'
    eps.append(dict(v=v, title=title, url=url, date=date, thumb=thumb, mins=round(split[v]['min']) if v in split else None))

DATA = json.dumps(dict(rows=rows, eps=eps), ensure_ascii=False)

page = """<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<title>خطة شورتس كورس الموشن جرافيك</title>
<style>
:root{--bg:#f3f1ec;--card:#fff;--ink:#222;--mute:#777;--A:#2d8ceb;--B:#8a5cd6;--C:#e0862b;--off:#c9c4bb}
*{box-sizing:border-box}
body{font-family:Cairo,"Segoe UI",Tahoma,sans-serif;background:var(--bg);color:var(--ink);margin:0;line-height:1.7}
header{position:sticky;top:0;z-index:5;background:#1f2430;color:#fff;padding:12px 20px;box-shadow:0 2px 8px #0003}
header h1{font-size:20px;margin:0 0 6px}
.stats{display:flex;gap:18px;flex-wrap:wrap;align-items:center;font-size:15px}
.stats b{font-size:20px;color:#ffd23f}
.bar{display:flex;height:10px;width:220px;border-radius:5px;overflow:hidden;background:#444}
.bar i{display:block;height:100%}
.tools{display:flex;gap:8px;flex-wrap:wrap;margin-top:8px}
button{font-family:inherit;font-size:14px;border:0;border-radius:8px;padding:5px 12px;cursor:pointer;background:#e9e6df;color:#222}
header button{background:#39404f;color:#fff}
header button.on{background:#ffd23f;color:#222}
button.main{background:#ffd23f;color:#222;font-weight:700}
main{max-width:1100px;margin:0 auto;padding:16px}
.help{background:#fff;border-right:4px solid #ffd23f;border-radius:8px;padding:10px 16px;margin-bottom:14px}
.ep{display:grid;grid-template-columns:230px 1fr;gap:16px;background:var(--card);border-radius:14px;padding:14px;margin:14px 0;box-shadow:0 1px 4px #0001}
.ep .side img{width:100%;border-radius:10px;display:block;aspect-ratio:16/9;object-fit:cover;background:#ddd}
.ep .side h2{font-size:17px;margin:8px 0 2px}
.ep .side .n{display:inline-block;background:#1f2430;color:#ffd23f;border-radius:6px;padding:0 8px;margin-left:6px;font-size:14px}
.ep .side .meta{font-size:13px;color:var(--mute)}
.ep .side a{font-size:13px;direction:ltr;unicode-bidi:isolate}
.shorts{display:flex;flex-direction:column;gap:8px}
.s{display:grid;grid-template-columns:34px 1fr;gap:10px;border:1px solid #eee;border-radius:10px;padding:8px 12px;transition:.15s}
.s.off{opacity:.42;background:#f7f6f3}
.s.off .t{text-decoration:line-through}
.s.hide{display:none}
.s input[type=checkbox]{width:24px;height:24px;margin-top:4px;cursor:pointer;accent-color:#2a9d5a}
.top{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
.num{font-weight:700;color:var(--mute);direction:ltr}
.t{font-weight:700;font-size:16px}
.tag{font-size:12px;border-radius:6px;padding:0 7px;color:#fff}
.tag.A{background:var(--A)}.tag.B{background:var(--B)}.tag.C{background:var(--C)}
.star{font-size:12px;background:#fff3c4;color:#8a6d00;border-radius:6px;padding:0 7px}
.fmt{font-size:12px;color:var(--mute);border:1px solid #ddd;border-radius:6px;padding:0 6px}
.row2{display:flex;gap:16px;flex-wrap:wrap;font-size:13px;color:#555;margin-top:2px}
.row2 code{direction:ltr;unicode-bidi:isolate;background:#eef3fb;border-radius:5px;padding:0 6px}
.hook{font-size:14px;margin-top:2px}.hook b{color:var(--mute);font-weight:600}
.mot{display:inline-flex;align-items:center;gap:6px}
.mot span{display:inline-block;width:70px;height:7px;background:#eee;border-radius:4px;overflow:hidden}
.mot span i{display:block;height:100%;background:#2a9d5a}
.note{width:100%;margin-top:6px;font-family:inherit;font-size:13px;border:1px solid #e3e0d8;border-radius:8px;padding:4px 8px;display:none}
.s.noting .note,.note.has{display:block}
.addnote{font-size:12px;padding:1px 8px;background:transparent;color:#2d8ceb}
.gone{border:1px dashed #ccc;border-radius:10px;padding:8px 12px;color:#888;font-size:14px}
#out{position:fixed;inset:auto 20px 20px 20px;max-width:700px;margin:auto;background:#1f2430;color:#fff;border-radius:12px;padding:14px;display:none;z-index:9}
#out pre{white-space:pre-wrap;direction:rtl;unicode-bidi:plaintext;text-align:right;background:#2b3140;padding:10px;border-radius:8px;max-height:40vh;overflow:auto}
@media(max-width:700px){.ep{grid-template-columns:1fr}}
</style></head><body>
<header>
<h1>خطة شورتس كورس الموشن جرافيك</h1>
<div class="stats">
 <div>هنعمل <b id="kept">0</b> شورت من <span id="all">0</span></div>
 <div>حوالي <b id="mins">0</b> دقيقة</div>
 <div class="bar" id="mix"></div><div id="mixtxt" style="font-size:13px"></div>
</div>
<div class="tools">
 <button onclick="setAll(true)">اختار الكل</button>
 <button onclick="dropStars()">شيل اللي عليهم ★</button>
 <span style="width:12px"></span>
 <button class="f on" data-f="">اعرض الكل</button>
 <button class="f" data-f="A">ريتش A بس</button>
 <button class="f" data-f="B">مهتمين B بس</button>
 <button class="f" data-f="off">اللي شيلتهم</button>
 <span style="flex:1"></span>
 <button class="main" onclick="copyOut()">خلصت: انسخ اختياري</button>
</div>
</header>
<main>
<div class="help">
✔ = هنعمله. <b>شيل العلامة</b> من أي شورت مش عايزه. ممكن تكتب ملاحظة على أي شورت من «+ ملاحظة».
اختيارك بيتحفظ لوحده في المتصفح. لما تخلص دوس <b>«خلصت: انسخ اختياري»</b> وابعتهولي في الشات.<br>
<span class="tag A">A</span> ريتش: أي حد يفهمه ·
<span class="tag B">B</span> للمهتمين بالموشن ·
<span class="tag C">C</span> بيوديهم للكورس كله ·
<span class="star">★</span> أضعف، أقترح نشيله لو عايز عدد أقل ·
الوقت الأزرق = جوه الحلقة نفسها.
</div>
<div id="list"></div>
</main>
<div id="out"><div style="display:flex;justify-content:space-between;align-items:center"><b>اتنسخ ✓ ابعته لي في الشات</b>
<button onclick="this.closest('#out').style.display='none'">قفل</button></div><pre id="outtxt"></pre></div>
<script>
const D = __DATA__;
const KEY = 'motion_shorts_plan_v1';
const st = JSON.parse(localStorage.getItem(KEY) || '{}');   // id -> {off:bool, note:str}
const save = () => localStorage.setItem(KEY, JSON.stringify(st));
const esc = s => String(s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
let filter = '';

function render(){
  const L = document.getElementById('list'); L.innerHTML = '';
  for (const e of D.eps){
    const rs = D.rows.filter(r => r.v === e.v);
    const div = document.createElement('section'); div.className = 'ep';
    div.innerHTML = `<div class="side"><img src="${e.thumb}" alt="">
      <h2><span class="n">${e.v <= 25 ? 'الحلقة ' + e.v : 'الختامية'}</span>${esc(e.title)}</h2>
      <div class="meta">${e.mins ? e.mins + ' دقيقة · ' : ''}بتنزل ${esc(e.date)}</div>
      ${e.url ? `<a href="${e.url}" target="_blank">${e.url}</a>` : ''}</div><div class="shorts"></div>`;
    const box = div.querySelector('.shorts');
    for (const r of rs){
      if (r.dropped){ box.insertAdjacentHTML('beforeend', `<div class="gone">✖ ${esc(r.title)} (${esc(r.rng)}): ${esc(r.hook)}</div>`); continue; }
      const s = st[r.id] || {};
      const el = document.createElement('div');
      el.className = 's' + (s.off ? ' off' : ''); el.dataset.id = r.id; el.dataset.typ = r.typ;
      el.innerHTML = `<input type="checkbox" ${s.off ? '' : 'checked'}>
       <div><div class="top"><span class="num">${r.id}</span><span class="t">${esc(r.title)}</span>
         <span class="tag ${r.typ}">${r.typ}</span>${r.fmt ? `<span class="fmt">${esc(r.fmt)}</span>` : ''}
         ${r.star ? '<span class="star">★ أضعف</span>' : ''}
         <button class="addnote">+ ملاحظة</button></div>
        <div class="hook"><b>الهوك:</b> ${esc(r.hook)}</div>
        <div class="row2">${r.rel ? `<span>في الحلقة <code style="color:#2d8ceb">${r.rel}</code></span>` : ''}
          <span>في الملف الكامل <code>${esc(r.rng)}</code></span>
          <span>الطول ~${r.sec} ث</span>
          <span class="mot">موشن <span><i style="width:${r.motion}%"></i></span> ${r.motion}%</span></div>
        <textarea class="note ${s.note ? 'has' : ''}" rows="1" placeholder="ملاحظتك على الشورت ده…">${esc(s.note || '')}</textarea></div>`;
      el.querySelector('input').onchange = ev => { (st[r.id] ||= {}).off = !ev.target.checked; save(); el.classList.toggle('off', !ev.target.checked); applyFilter(); stats(); };
      el.querySelector('.addnote').onclick = () => { el.classList.add('noting'); el.querySelector('.note').focus(); };
      el.querySelector('.note').oninput = ev => { (st[r.id] ||= {}).note = ev.target.value; save(); };
      box.appendChild(el);
    }
    L.appendChild(div);
  }
  applyFilter(); stats();
}
function live(){ return D.rows.filter(r => !r.dropped); }
function stats(){
  const all = live(), k = all.filter(r => !(st[r.id] || {}).off);
  document.getElementById('kept').textContent = k.length;
  document.getElementById('all').textContent = all.length;
  document.getElementById('mins').textContent = Math.round(k.reduce((a, r) => a + r.sec, 0) / 60);
  const n = t => k.filter(r => r.typ === t).length, tot = k.length || 1;
  const p = t => Math.round(100 * n(t) / tot);
  document.getElementById('mix').innerHTML = ['A','B','C'].map(t => `<i style="width:${100*n(t)/tot}%;background:var(--${t})"></i>`).join('');
  document.getElementById('mixtxt').textContent = `A ${p('A')}% · B ${p('B')}% · C ${p('C')}%  (هدفك 55 / 35 / 10)`;
}
function applyFilter(){
  document.querySelectorAll('.s').forEach(el => {
    const off = el.classList.contains('off');
    el.classList.toggle('hide', filter === 'off' ? !off : (filter && el.dataset.typ !== filter));
  });
  document.querySelectorAll('.ep').forEach(ep => ep.style.display = ep.querySelector('.s:not(.hide)') || (!filter && ep.querySelector('.gone')) ? '' : 'none');
}
function setAll(v){ live().forEach(r => (st[r.id] ||= {}).off = !v); save(); render(); }
function dropStars(){ live().forEach(r => { if (r.star) (st[r.id] ||= {}).off = true; }); save(); render(); }
document.querySelectorAll('.f').forEach(b => b.onclick = () => {
  document.querySelectorAll('.f').forEach(x => x.classList.remove('on')); b.classList.add('on'); filter = b.dataset.f; applyFilter(); });
function copyOut(){
  const all = live(), off = all.filter(r => (st[r.id] || {}).off), notes = all.filter(r => ((st[r.id] || {}).note || '').trim());
  let t = `خطة الشورتس: هنعمل ${all.length - off.length} من ${all.length}\\n`;
  t += off.length ? `شيلت: ${off.map(r => r.id).join('، ')}\\n` : 'مشيلتش حاجة\\n';
  off.forEach(r => t += `  ✖ ${r.id} ${r.title}\\n`);
  if (notes.length){ t += 'ملاحظات:\\n'; notes.forEach(r => t += `  ${r.id} ${r.title}: ${st[r.id].note.trim()}\\n`); }
  navigator.clipboard.writeText(t).catch(() => {});
  document.getElementById('outtxt').textContent = t; document.getElementById('out').style.display = 'block';
}
render();
</script></body></html>"""

(P / 'خطة_الشورتس.html').write_text(page.replace('__DATA__', DATA), encoding='utf-8')
print('rows', len(rows), 'eps', len(eps), 'links', len(links))
