import json,html
S=r'C:/Users/alymo/AppData/Local/Temp/claude/9fe89cca04943d40/0e218bab-e452-4d4a-9e54-762da67eb56f/scratchpad'
OUT=r'E:/root/output/_claude/Aly Shorosh - Content Creator/automations/video-maker/projects/2026-10-20 youtube motionGraphics course/تحليل_الكورس.html'
D=json.load(open(S+'/stats.json',encoding='utf-8'))
END=35924.84
def hms(s):
    s=int(round(s)); return '%d:%02d:%02d'%(s//3600,s%3600//60,s%60)
def mm(m): m=int(round(m)); return '%d:%02d'%(m//60,m%60) if m>=60 else '%d د'%m
AREA={'anim':('الحركة والكي فريم والجراف','#7c5cff'),'assets':('تجهيز الملفات: فوتوشوب واليستريتور','#2bb3a3'),
'text':('الكتابة','#ff8a3d'),'shapes':('الأشكال Shape Layers','#e8b400'),'character':('الشخصيات والـ Lip Sync','#ff5c8a'),
'concepts':('المصطلحات والتصميم','#5c9dff'),'ui':('واجهة البرنامج والإعداد','#8899aa'),'vfx':('VFX: كروما وروتو وتتبع','#29a35a'),
'breakdown':('تفكيك شغلك الحقيقي','#b06cd9'),'3d':('الـ 3D','#00a3cc'),'practice':('تاسكات ومراجعة','#b8a98c'),
'finish':('التشطيب والبلاجنز','#d97a5c'),'masks':('Masks و Mattes','#4c6ef5'),'export':('التصدير والرندر','#c0392b'),
'effects':('الإفكتات الجاهزة','#f08c00'),'audio':('الصوت والسرعة','#12b886')}
area=sorted(D['area'].items(),key=lambda x:-x[1]); tot=sum(v for k,v in area); amax=area[0][1]
bars=''.join(f'<div class="bar"><span class="bl">{AREA[k][0]}</span><span class="bt"><i style="width:{v/amax*100:.1f}%;background:{AREA[k][1]}"></i></span><span class="bv">{mm(v)} · {v/tot*100:.0f}%</span></div>' for k,v in area)
strip=''.join(f'<i title="{hms(r["s"])} {html.escape(r["label"])}" style="width:{(r["e"]-r["s"])/END*100:.3f}%;background:{AREA[r["area"]][1]}"></i>' for r in D['rows'])
trs=''.join(f'<tr><td class="t">{hms(r["s"])}</td><td><b class="dot" style="background:{AREA[r["area"]][1]}"></b>{html.escape(r["label"])}</td><td>{mm(r["min"])}</td><td>{r["wpm"]:.0f}</td></tr>' for r in D['rows'])
SRC=[(0,8653,'سيشن 1 لايف 2021','#5c9dff'),(8653,16043,'سيشن 2 — 2021، سجلتها تاني لوحدك','#7c5cff'),(16043,19120,'تسجيل جديد 2026','#ff8a3d'),
(19120,21315,'سيشن قديمة','#a5b4c8'),(21315,34920,'تسجيل جديد 2026','#ff8a3d'),(34920,END,'تسجيلات قديمة + صوتك جديد','#29a35a')]
srcbar=''.join(f'<i style="width:{(b-a)/END*100:.2f}%;background:{c}" title="{n}"></i>' for a,b,n,c in SRC)
srcrows=''.join(f'<tr><td><b class="dot" style="background:{c}"></b>{n}</td><td class="t">{hms(a)} ← {hms(b)}</td><td class="t">{hms(b-a)}</td></tr>' for a,b,n,c in SRC)
new26=(19120-16043)+(34920-21315)
EX=[('1.3a','مصطلحات الموشن',1,'0:26'),('1.3b','قوانين الأنيميشن الـ 12',0,'اتذكرت بس 8:04'),('1.3c','مصطلحات الشكل السينمائي (Aspect، فريم ريت، سلو موشن)',1,'0:30'),('1.3d','مبادئ الفن والتصميم',1,'0:20'),
('2.1a','الأداء والتشغيل (جودة الـ Preview)',1,'1:00'),('2.1b','إعدادات الـ Composition',1,'0:52'),('2.1c','الـ Preferences',0,'—'),
('2.2a','الواجهة والـ Panels',1,'0:42'),('2.2b','الـ Workspaces',1,'0:46'),('2.2c','التايم لاين والتحكم',1,'1:03'),('2.2d','الـ Markers',0,'—'),('2.2e','الـ Guides والـ Grids',1,'5:03'),
('3.1a','الاستيراد',1,'1:01'),('3.1b','تنظيم الملفات في المشروع',1,'0:58'),('3.2a','أنواع الطبقات',1,'4:28'),('3.2b','الطبقات في التايم لاين',1,'1:03'),('3.2c','إظهار وإخفاء',1,'1:17'),('3.2d','Precompose و Parenting',1,'5:44'),('3.2e','الـ Anchor Point',1,'1:12'),
('4.1a','الأشكال والعناصر',1,'5:55'),('4.1b','Opacity و Track Mattes و Masks',1,'7:06'),('4.2a','إنشاء نص',1,'4:28'),('4.2b','Character و Paragraph',1,'4:35'),('4.2c','Motion Graphics Templates',0,'—'),
('4.3a','ظبط الطبقات في التايم لاين',1,'1:07'),('4.3b','الـ Transform',1,'1:10'),('4.4a','Tracking و Stabilizing',1,'9:45'),('4.4b','سرعة الطبقة',1,'7:43'),('4.4c','الـ 3D',1,'8:33'),('4.5a','Effects & Presets',1,'4:50'),
('5.1a','الكي فريمز',1,'1:23'),('5.1b','الـ Interpolation',1,'3:50'),('5.2a','كي فريمز على إفكت',1,'5:13'),('5.2b','الـ Expressions',1,'9:07'),('5.3a','تحريك الـ Masks',1,'7:18'),('5.3b','تحريك الـ Track Mattes',1,'7:12'),('5.4a','Text Animators',1,'5:20'),
('6.1a','فحص المشروع قبل التسليم',0,'—'),('6.1b','أرشفة المشروع (Collect Files)',0,'—'),('6.2a','تصدير فريم صورة',0,'—'),('6.2b','تصدير الفيديو',1,'2:02')]
DO=[('أساسيات','تثبيت وإعداد وواجهة',1,'0:42'),('أساسيات','خط الشغل + استيراد PSD و AI',1,'3:15'),('أساسيات','الطبقات',1,'1:03'),('أساسيات','أنواع الطبقات',1,'4:28'),('أساسيات','Mattes و Blending Modes',1,'7:06'),('أساسيات','الإفكتات',1,'4:50'),('أساسيات','Comps و Precomps',1,'9:00'),('أساسيات','التايم لاين',1,'1:03'),('أساسيات','تمرين: عناوين',1,'4:28'),
('3D','مقدمة الـ 3D',1,'8:33'),('3D','كاميرات وإضاءة وضل',1,'8:39'),('3D','حيل الـ 3D',0,'—'),('3D','محرك Cinema 4D',0,'اتذكر بس'),('3D','Cineware ورندرات من برا',0,'اتذكر بس 8:50'),('3D','تمرين: عمق لصورة',0,'—'),
('موشن','Shape Layers',1,'5:55'),('موشن','Text Animation',1,'5:20'),('موشن','تمرين: تحريك لوجو',0,'تفكيك بس 6:55'),
('بوست','Tracking',1,'9:45'),('بوست','Keying',1,'8:18'),('بوست','Rotoscoping',1,'8:21'),('بوست','تمرين: عنوان جوه فيديو حقيقي',1,'9:52'),
('متقدم','Expressions',1,'9:07'),('متقدم','Scripts (DUIK و RubberHose)',1,'7:56 (عرض شغل قديم بـ DUIK)'),('متقدم','Plugins',1,'9:38')]
def tbl(L,key):
    return ''.join(f'<tr class="{"y" if ok else "n"}"><td>{a}</td><td>{html.escape(b)}</td><td>{"✓" if ok else "✗"}</td><td class="t">{c}</td></tr>' for a,b,ok,c in L)
exy=sum(x[2] for x in EX); doy=sum(x[2] for x in DO)
def ring(p,c,label,sub):
    return f'<div class="ring"><svg viewBox="0 0 120 120"><circle cx="60" cy="60" r="50" class="rb"/><circle cx="60" cy="60" r="50" class="rf" style="stroke:{c};stroke-dasharray:{p*3.1416:.1f} 400"/></svg><b>{p}%</b><span>{label}</span><small>{sub}</small></div>'
quiet=' · '.join('%d:%02d'%(m//60,m%60) for m in D['quiet']); weak=' · '.join('%d:%02d'%(m//60,m%60) for m in D['weak'])
PARTS=[('1','ابدأ صح: من الصفر لحد ما تجهّز ملفاتك',0,13500,'المصطلحات ← واجهة البرنامج ← النحلة والوردة ← الرندر ← Raster و Vector ← فوتوشوب ← اليستريتور',
  ('«كورس افتر افكت للمبتدئين – الجزء الأول»','«أول فيديو موشن ليك»','النحلة بتطير وبتبص في اتجاه الحركة + Motion Blur (1:55) — «من صفر.. لأول فيديو متحرك»')),
 ('2','حرّك صح: الجراف والكتابة والأشكال',13500,25560,'أنواع الكي فريم ← Graph Editor ← الكتابة والعربي ← Text Animators ← Null ← Shape Layers ← المورف ← تفكيك شغلك',
  ('«شرح الجراف ايديتور والتكست»','«ليه حركتك شكلها آلي؟»','الكورتين بيبدأوا ويخلصوا مع بعض وحركتهم مختلفة (3:51) — «نفس المسافة. نفس الوقت. ليه مختلفين؟»')),
 ('3','اخفي وركّب: ماسك وشخصيات و VFX و 3D',25560,END,'Track Mattes ← Masks ← الصوت والسرعة ← الشخصيات ← الكروما والروتو ← 3D ← Lip Sync ← Blending ← البلاجنز ← Content-Aware ← Tracking',
  ('«شرح الماسك والتراكينج»','«صورة طالعة من الدخان»','الحجر بيختفي من الفيديو بالـ Content-Aware Fill (9:43) — «الحجر اختفى.. من الفيديو»'))]
parts=''
for n,name,a,b,inside,(bad,better,best) in PARTS:
    parts+=f'''<div class="part"><div class="pn">{n}</div><div class="pb"><h3>{name}</h3><div class="pt">{hms(a)} ← {hms(b)} · <b>{hms(b-a)}</b></div>
<p>{inside}</p><div class="ladder"><div><em>ضعيف</em>{bad}</div><div><em>أحسن</em>{better}</div><div class="best"><em>الأفضل</em>{best}</div></div></div></div>'''
pbar=''.join(f'<i style="width:{(b-a)/END*100:.2f}%"><span>{n}</span></i>' for n,name,a,b,*_ in PARTS)

PROGS=[('كورسك','مصر · مجاني · أونلاين','9:58','#7c5cff'),('Almentor: أساسيات After Effects','عربي · أونلاين','2:32',''),('Almentor: أساسيات الموشن','عربي · أونلاين','2:24',''),
('AUC SCE شهادة الموشن','مصر · حضوري · 9,600 ج','80 ساعة',''),('Domestika','إسبانيا · أونلاين','14:02',''),('SoM Kickstart','أمريكا · أونلاين','16:28',''),
('SoM Animation Bootcamp','أمريكا · أونلاين','18:40',''),('SoM Expression Session','أمريكا · أونلاين','24:13',''),('Ben Marriott','أستراليا · أونلاين','10+',''),
('UC San Diego Extension','أمريكا · 10 أسابيع · 595$','—',''),('FIT New York','أمريكا · شهادة','—',''),('VFS Vancouver','كندا · سنة دبلومة','12 شهر','')]
TOP=['المصطلحات وقواعد التصميم','الواجهة والـ Composition','الكي فريمز','الـ Easing والـ Graph Editor','تجهيز فوتوشوب واليستريتور','الكتابة والـ Text Animators',
'Shape Layers','Masks و Track Mattes','Parenting و Null','الصوت والسرعة','تحريك الشخصيات','Keying و Roto','Tracking و Stabilize','3D كاميرا وإضاءة',
'Expressions','التصدير','قوانين الأنيميشن الـ 12','الفكرة والستوري بورد']
# 2=✓ 1=جزئي/ذكر 0=مش مذكور في صفحتهم
M=[[2,2,2,2,2,2,2,2,2,2,2,2,2,2,1,1,1,1],
[0,2,2,1,0,2,2,1,2,2,1,2,2,2,1,2,0,0],
[1,2,2,1,1,1,2,0,0,1,0,0,0,1,0,2,0,2],
[0,2,0,0,2,1,0,0,0,0,0,1,0,1,0,2,0,0],
[2,2,2,0,2,2,2,2,0,0,0,2,2,2,2,0,0,0],
[0,2,2,2,2,2,0,2,0,2,0,0,0,0,0,0,0,0],
[0,0,0,2,0,0,0,0,0,0,0,0,0,0,0,0,2,1],
[0,0,0,0,0,0,0,0,0,0,0,0,0,0,2,0,0,0],
[0,0,0,0,0,0,2,0,0,0,2,0,0,0,0,0,0,0],
[0,2,2,0,0,2,0,2,0,2,0,0,0,1,0,2,0,0],
[2,0,2,0,0,2,2,2,2,2,0,0,0,0,1,0,2,2],
[1,0,0,0,0,2,0,1,0,0,2,1,2,2,0,0,2,1]]
SYM={2:'<b class="m2">✓</b>',1:'<b class="m1">~</b>',0:'<b class="m0">·</b>'}
mh='<tr><th>الموضوع</th>'+''.join(f'<th class="vh"><span>{html.escape(n)}</span></th>' for n,*_ in PROGS)+'</tr>'
mb=''.join('<tr><td>'+html.escape(tp)+'</td>'+''.join(f'<td class="mc{" me" if j==0 else ""}">{SYM[M[j][i]]}</td>' for j in range(len(PROGS)))+'</tr>' for i,tp in enumerate(TOP))
mb+='<tr class="tot"><td>المجموع (✓ = 1، ~ = نص)</td>'+''.join(f'<td class="mc{" me" if j==0 else ""}">{sum(M[j])/2:g}</td>' for j in range(len(PROGS)))+'</tr>'
proglist=''.join(f'<tr><td>{html.escape(n)}</td><td>{d}</td><td class="t">{h}</td></tr>' for n,d,h,c in PROGS)
HRS=[('كورسك',9.98,'#7c5cff'),('Almentor أساسيات AE',2.53,'#bbb'),('Almentor أساسيات الموشن',2.4,'#bbb'),('Coursera (EDUCBA)',5,'#bbb'),('Ben Marriott',10,'#bbb'),('Domestika',14.03,'#bbb'),('SoM Kickstart',16.47,'#bbb'),('SoM Animation Bootcamp',18.66,'#bbb'),('SoM Expression Session',24.22,'#bbb')]
hrsbars=''.join(f'<div class="bar"><span class="bl">{"<b>"+n+"</b>" if n=="كورسك" else n}</span><span class="bt"><i style="width:{v/24.22*100:.1f}%;background:{c}"></i></span><span class="bv">{int(v)}:{round(v%1*60):02d}</span></div>' for n,v,c in HRS)

H=f'''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>كورس الموشن جرافيك — التحليل والأرقام</title>
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;800&display=swap" rel="stylesheet">
<style>
:root{{--bg:#f6f5f2;--card:#fff;--ink:#1d1d24;--mute:#6b6b78;--line:#e7e4dd;--acc:#7c5cff}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.7 Cairo,Tahoma,sans-serif}}
.wrap{{max-width:1080px;margin:auto;padding:32px 20px 80px}}
h1{{font-size:34px;margin:0 0 4px}}h2{{font-size:24px;margin:48px 0 12px}}h3{{margin:0;font-size:19px}}
.sub{{color:var(--mute)}}.card{{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px 22px}}
.tiles{{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px;margin-top:22px}}
.tile{{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px 16px}}.tile b{{display:block;font-size:28px;font-weight:800}}.tile span{{color:var(--mute);font-size:14px}}
.strip{{display:flex;height:34px;border-radius:10px;overflow:hidden;margin:10px 0}}.strip i{{display:block;height:100%}}
.bar{{display:grid;grid-template-columns:250px 1fr 110px;gap:10px;align-items:center;margin:6px 0}}.bt{{background:#efece6;border-radius:8px;height:20px;overflow:hidden}}.bt i{{display:block;height:100%;border-radius:8px}}.bv{{font-size:14px;color:var(--mute)}}
table{{width:100%;border-collapse:collapse;font-size:15px}}td,th{{padding:7px 8px;border-bottom:1px solid var(--line);text-align:right}}th{{color:var(--mute);font-weight:600}}
.t{{direction:ltr;text-align:right;font-variant-numeric:tabular-nums;color:var(--mute);white-space:nowrap}}
.dot{{display:inline-block;width:10px;height:10px;border-radius:50%;margin-left:8px}}
tr.n td{{color:#b03a2e}}tr.y td:nth-child(3){{color:#29a35a;font-weight:800}}tr.n td:nth-child(3){{font-weight:800}}
.rings{{display:flex;gap:18px;flex-wrap:wrap;justify-content:center}}.ring{{position:relative;width:200px;text-align:center}}
.ring svg{{width:150px;transform:rotate(-90deg)}}.rb{{fill:none;stroke:#ece9e2;stroke-width:12}}.rf{{fill:none;stroke-width:12;stroke-linecap:round}}
.ring b{{position:absolute;top:52px;left:0;right:0;font-size:30px;font-weight:800}}.ring span{{display:block;font-weight:700}}.ring small{{color:var(--mute)}}
.hrs .bar{{grid-template-columns:200px 1fr 80px}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:14px}}@media(max-width:800px){{.two{{grid-template-columns:1fr}}.bar{{grid-template-columns:130px 1fr 90px}}}}
ul{{margin:6px 0;padding-right:20px}}
.opt{{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}}@media(max-width:800px){{.opt{{grid-template-columns:1fr}}}}
.opt .card.win{{border:2px solid var(--acc)}}.badge{{background:var(--acc);color:#fff;border-radius:20px;padding:1px 10px;font-size:13px;margin-right:6px}}
.pbar{{display:flex;height:40px;border-radius:10px;overflow:hidden;gap:3px;margin:12px 0 18px}}.pbar i{{background:var(--acc);display:flex;align-items:center;justify-content:center;color:#fff;font-style:normal;font-weight:800}}
.pbar i:nth-child(even){{background:#a693ff}}
.part{{display:flex;gap:14px;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px;margin:12px 0}}
.pn{{flex:0 0 52px;height:52px;border-radius:14px;background:var(--acc);color:#fff;font-size:26px;font-weight:800;display:flex;align-items:center;justify-content:center}}
.pb{{flex:1}}.pt{{color:var(--mute);direction:rtl}}.pb p{{margin:6px 0 10px}}
.ladder{{display:grid;grid-template-columns:1fr 1fr 2fr;gap:8px}}@media(max-width:800px){{.ladder{{grid-template-columns:1fr}}}}
.ladder div{{background:#f4f2ee;border-radius:10px;padding:8px 10px;font-size:15px}}.ladder em{{display:block;font-style:normal;font-size:12px;color:var(--mute)}}
.ladder .best{{background:#efeaff;border:1px solid #cfc3ff}}
.mwrap{{overflow-x:auto}}.mx th.vh{{height:150px;vertical-align:bottom;padding:4px}}.mx th.vh span{{writing-mode:vertical-rl;transform:rotate(180deg);white-space:nowrap;font-size:13px}}.mx td.mc{{text-align:center;padding:5px}}.mx td.me{{background:#f1edff}}.m2{{color:#29a35a}}.m1{{color:#e8a100}}.m0{{color:#c9c4ba}}.mx tr.tot td{{font-weight:800;border-top:2px solid var(--line)}}.opts tr.win td{{background:#f1edff}}
details summary{{cursor:pointer;font-weight:700}}
.note{{font-size:14px;color:var(--mute)}}
</style></head><body><div class="wrap">
<h1>كورس الموشن جرافيك — التحليل والأرقام</h1>
<div class="sub">من الـ transcript بس (الصوت)، 4 ديسمبر 2026. الأوقات = أوقات الـ MP3 الأصلي، وقريبة لحد الدقيقة.</div>
<div class="tiles">
<div class="tile"><b>9:58:44</b><span>طول الكورس</span></div>
<div class="tile"><b>{len(D["rows"])}</b><span>موضوع</span></div>
<div class="tile"><b>{D["words"]:,}</b><span>كلمة (~{D["words"]/(END/60):.0f} في الدقيقة)</span></div>
<div class="tile"><b>{hms(new26)}</b><span>متسجل جديد 2026</span></div>
<div class="tile"><b>{round(exy*100/len(EX))}%</b><span>من امتحان Adobe</span></div>
<div class="tile"><b>3</b><span>أجزاء (الاقتراح)</span></div><div class="tile"><b>11</b><span>كورس ومعهد في المقارنة</span></div>
</div>

<h2>الملف متكوّن من إيه؟</h2>
<div class="card"><div class="strip">{srcbar}</div>
<table><tr><th>التسجيل</th><th>من ← لحد</th><th>المدة</th></tr>{srcrows}</table>
<p class="note">الدليل من كلامك: 2:24:24 «الفيديو ما تسجلش الصوت بتاعي» · 4:25:03 «التسجيل قطع، المساحة خلصت» · 4:27:35 «متسجل سنة 2026» · 5:55 «أشوفكم يوم سبت» · 9:42 «بكلمكم من ورا المونتاج».</p></div>

<h2>الوقت راح فين؟</h2>
<div class="card">{bars}
<div class="strip" style="margin-top:18px">{strip}</div><div class="note">الشريط = الكورس كله من اليمين للشمال، كل لون موضوع (وقّف الماوس على أي حتة).</div></div>

<h2>المقارنة بالدنيا</h2>
<div class="card"><h3>الطول (الكورسات الأونلاين)</h3><div class="hrs" style="margin-top:10px">{hrsbars}</div>
<p class="note">البرامج الحضورية أطول بكتير ومش زي بعض: AUC شهادة الموشن 80 ساعة حضوري (9,600 ج)، UC San Diego 10 أسابيع، VFS دبلومة سنة، SCAD بكالوريوس (180 ساعة دراسية بنظام الترم).</p></div>

<div class="card" style="margin-top:14px"><h3>المواضيع: كورسك قصاد {len(PROGS)-1} كورس ومعهد</h3>
<div class="mwrap"><table class="mx">{mh}{mb}</table></div>
<p class="note">✓ = مكتوب في صفحتهم إنه بيتشرح · ~ = جزء منه أو اتذكر · <b>·</b> = مش مكتوب في صفحتهم (ممكن يكون موجود ومش مكتوب). صفحات الكورسات بتكتب العناوين بس، فالجدول ده مقارنة عناوين مش عمق. اللي في عمود «كورسك» من الـ transcript نفسه. FIT New York من ملخص لصفحة طويلة.</p></div>

<div class="card" style="margin-top:14px"><h3>المقارنة بالبنود الرسمية</h3><div class="rings">
{ring(round(exy*100/len(EX)),'#7c5cff','امتحان Adobe الرسمي',f'{exy} من {len(EX)} بند')}
{ring(round(doy*100/len(DO)),'#ff8a3d','Domestika',f'{doy} من {len(DO)} وحدة شرح')}
{ring(100,'#29a35a','School of Motion Kickstart','5 من 5 أسابيع')}
</div><p class="note">الأداة اللي اتشرحت = متغطية، اللي اتذكرت بس = لأ. بنود الشغل مع العميل والحقوق (7 بنود) برا الحساب. تصحيح شغل الطلبة مش محسوب في أي مقارنة.</p></div>

<details class="card" style="margin-top:10px"><summary>امتحان Adobe بند بند ({exy}/{len(EX)})</summary><table><tr><th>البند</th><th>الموضوع</th><th></th><th>فين</th></tr>{tbl(EX,0)}</table></details>
<details class="card" style="margin-top:10px"><summary>Domestika وحدة وحدة ({doy}/{len(DO)})</summary><table><tr><th>الكورس</th><th>الوحدة</th><th></th><th>فين</th></tr>{tbl(DO,0)}</table></details>

<div class="two" style="margin-top:14px">
<div class="card"><h3>كورسك فيه زيادة</h3><ul>
<li>تاريخ وخريطة الجرافيك + لغة الفيديو قبل البرنامج</li><li>تجهيز الملفات في فوتوشوب واليستريتور (ساعة و15 دقيقة)</li>
<li>الكتابة بالعربي جوه After Effects</li><li>تحريك الشخصيات: Puppet و DUIK و RubberHose و Character Animator والـ AI</li>
<li>تفكيك شغلك الحقيقي من 2013 لـ 2017 (32 دقيقة)</li><li>بالمصري، ومشروع واحد بيكبر (النحلة)</li></ul></div>
<div class="card"><h3>ناقص (يتحل بكروت ⚡ 2026 أو فصل زيادة)</h3><ul>
<li>قوانين الأنيميشن الـ 12 (اتذكرت بس)</li><li>الستوري بورد (اتذكر بسرعة في 9:32)</li><li>التصدير الحديث (عندك رندر وقع + FFmpeg 2:02 → 2:14)</li>
<li>تصحيح الألوان (Almentor و Kickstart فيهم)</li><li>Collect Files و Motion Graphics Templates و Markers</li></ul></div></div>
<div class="two" style="margin-top:14px">
<div class="card"><h3>مصر والعربي</h3><ul>
<li>الكورسات العربي الأونلاين اللي لقيتها (Almentor) طولها ساعتين ونص تقريبا، وكورسك 4 أضعافها.</li>
<li>Almentor أساسيات AE فيه حاجات مش عندك: تصحيح الألوان (Color Correction) وشيل النويز. وعندك انت حاجات مش عنده: Graph Editor، Track Mattes، تجهيز الملفات، الشخصيات.</li>
<li>AUC: 80 ساعة حضوري بـ 9,600 جنيه، وبتاخد Premiere و After Effects مع بعض. صفحتهم مكتوب فيها النتايج بس من غير دروس.</li>
<li>ITI و Mahara-Tech: ملقتش منهج موشن منشور (منصة Mahara-Tech مفيهاش مسار موشن). DEPI و Creativa: ملقتش صفحة منهج.</li></ul></div>
<div class="card"><h3>برا</h3><ul>
<li>الكورسات الكبيرة متقسمة: School of Motion عامل الأساسيات في كورس، وقوانين الحركة في كورس (18:40)، والـ Expressions لوحدها في كورس (24:13).</li>
<li>كورسك بيجمع حتة من الثلاثة في 10 ساعات، وده بيخليه أوسع من أي كورس مبتدئين واحد في الجدول.</li>
<li>المعاهد والجامعات (FIT و VFS) بيبدأوا بقوانين الأنيميشن والستوري بورد، ودول أضعف حاجتين عندك.</li></ul></div></div>

<h2>لو شرحت الـ Expressions بالتفصيل؟</h2>
<div class="card"><div class="two">
<div><h3>اللي عندك دلوقتي</h3><ul><li>حوالي <b>11 دقيقة</b> من 10 ساعات (أقل من 2%).</li><li>9:07 → 9:17: Slider + Expression عشان البق يتكلم (باظ وبعدين اشتغل).</li><li>7:03: ذِكر سريع.</li></ul></div>
<div><h3>هيفرق في إيه؟</h3><ul>
<li><b>الأرقام مش هتتغير:</b> امتحان Adobe و Domestika حاسبينها خلاص لأنك طبقت Expression فعلا.</li>
<li><b>اللي هيتغير: مستوى الكورس.</b> من الـ 11 كورس في الجدول، 3 بس ذكروا الـ Expressions، وواحد بس (School of Motion) عامل لها كورس كامل 24 ساعة. يعني الشرح بالتفصيل هيطلّع كورسك من «مبتدئين» لـ «مبتدئين + متوسط» بالعربي.</li>
<li><b>للمبتدئ:</b> الذِكر السريع كفاية. هو محتاج الأول الكي فريم والجراف.</li></ul></div></div>
<p><b>رأيي:</b> لو هتزود حاجة، زوّد فصل قصير (20–30 دقيقة) بأشهر 5: <bdi>wiggle</bdi> و <bdi>loopOut</bdi> و <bdi>time</bdi> و <bdi>linear</bdi> والـ Sliders، وإزاي تطلب الكود من الـ AI وتفهمه. ده يبقى فصل «زيادة» في آخر الكورس. لكن لو هتختار حاجة واحدة بس تزودها، <b>قوانين الأنيميشن الـ 12 أهم للمبتدئ</b> (FIT و VFS و School of Motion بيبدأوا بيها، وعندك اتذكرت بس).</p></div>

<h2>يتقسم إزاي؟</h2>
<div class="card"><table class="opts"><tr><th>التقسيمة</th><th>الطول</th><th>بتمشي على إيه</th><th>رأيي</th></tr>
<tr><td>فيديو واحد</td><td class="t">9:58</td><td>الكورس كله</td><td>طويل جدا، وأطول من أي حاجة عملناها 3 مرات</td></tr>
<tr><td>جزئين</td><td class="t">4:27 + 5:31</td><td>الحد بين 2021 و 2026 (4:27:23) = أساسيات / أدوات</td><td>طبيعية، بس كل جزء طويل قوي</td></tr>
<tr class="win"><td><b>3 أجزاء</b> <span class="badge">الاقتراح</span></td><td class="t">3:45 + 3:21 + 2:52</td><td>ابدأ صح / حرّك صح / اخفي وركّب. القطع عند 3:45 («دلوقتي هنخش على المرحلة التانية») و 7:06 (بداية الماسك)</td><td>أطول زي ما انت حاسس، ومتوازنة، وكل جزء ليه نتيجة واضحة</td></tr>
<tr><td>5 أجزاء</td><td class="t">1:25 → 2:39</td><td>السيشنز</td><td>زي كورساتك اللي فاتت، بس انت شايف الناس محتاجة أطول</td></tr>
<tr><td>13 حلقة</td><td class="t">27 د → 1:20</td><td>موضوع لكل حلقة</td><td>قصيرة وكتير</td></tr>
<tr><td>كامل + أجزاء</td><td class="t">9:58 + 3 أجزاء</td><td>نفس المحتوى مرتين</td><td>المشاهدات هتتقسم على نسختين، مش محتاجينها</td></tr>
<tr><td>حسب المستوى</td><td class="t">—</td><td>مبتدئ / متوسط</td><td>ده نفسه تقسيمة الجزئين تقريبا</td></tr></table>
<p class="note">في كل الحالات: فصول وفواصل جوه كل جزء زي كورس بريمير. الوصول (Reach) هييجي من الشورتس.</p></div>

<h2>الـ 3 أجزاء + الهوك بتاع كل جزء</h2>
<div class="pbar">{pbar}</div>
{parts}
<p class="note">الهوك من الجزء نفسه (لقطة حصلت فعلا + 6 كلمات أو أقل على الشاشة)، من غير صوت AI. «ضعيف» = اسم الموضوع بس، «أحسن» = سؤال، «الأفضل» = نشوف النتيجة الأول وبعدين نسأل. هوك الجزء 3 من آخره: بيوعد بحاجة هتيجي.</p>

<h2>كل المواضيع بالتفصيل</h2>
<details class="card"><summary>{len(D["rows"])} موضوع بالوقت والمدة وسرعة الكلام</summary><table><tr><th>من</th><th>الموضوع</th><th>المدة</th><th>كلمة/دقيقة</th></tr>{trs}</table></details>

<h2>حاجات محتاجة تتسمع أو تتصلح</h2>
<div class="card"><table>
<tr><td class="t">2:02 → 2:14</td><td>الرندر وقع + QuickTime + FFmpeg ← كارت ⚡ للتصدير الحديث (أتأكد من صفحة Adobe الأول)</td></tr>
<tr><td class="t">2:24:24</td><td>السيشن 2 اتسجلت تاني لأن الزوم مسجلش صوتك</td></tr>
<tr><td class="t">4:25:03</td><td>التسجيل اتقطع (الهارد اتملى)</td></tr>
<tr><td class="t">7:14</td><td>كلام جانبي عن تنزيل فيديو من يوتيوب</td></tr>
<tr><td class="t">9:12 → 9:15</td><td>الـ Expression باظ وبعدين اشتغل ← كارت فيه الكود الشغال</td></tr>
<tr><td class="t">9:58:44</td><td><b>الكورس بيخلص في نص جملة</b> ← محتاج ختام</td></tr>
<tr><td>دقايق هادية</td><td class="t">{quiet}</td></tr>
<tr><td>الـ transcript ضعيف</td><td class="t">{weak}</td></tr></table>
<p class="note">«دقايق هادية» = أقل من 25 ثانية كلام في الدقيقة (غالبا شغل على الشاشة من غير كلام). «الـ transcript ضعيف» = الدقايق اللي ثقة الـ Whisper فيها قليلة، محتاج أسمعها.</p></div>

<h2>المصادر</h2>
<div class="card"><ul>
<li>Adobe Certified Professional — After Effects (الدليل مبني على نسخة 2025): <a href="https://certifiedprofessional.adobe.com/after-effects">certifiedprofessional.adobe.com/after-effects</a></li>
<li>Domestika — Introduction to After Effects (61 درس، 14:02): <a href="https://www.domestika.org/en/courses/304-introduction-to-after-effects">domestika.org/en/courses/304</a></li>
<li>School of Motion — After Effects Kickstart (16.28+ ساعة): <a href="https://www.schoolofmotion.com/courses/after-effects-kickstart">schoolofmotion.com/courses/after-effects-kickstart</a></li>
<li>School of Motion — Animation Bootcamp (18.66+ ساعة): <a href="https://www.schoolofmotion.com/courses/animation-bootcamp">schoolofmotion.com/courses/animation-bootcamp</a></li>
<li>School of Motion — Expression Session (24.22+ ساعة): <a href="https://www.schoolofmotion.com/courses/expression-session">schoolofmotion.com/courses/expression-session</a></li>
<li>Ben Marriott — Master Motion Design (10+ ساعات): <a href="https://www.benmarriott.com/mastermotiondesign">benmarriott.com/mastermotiondesign</a></li>
<li>Coursera (EDUCBA) — Master Motion Graphics in After Effects (5 ساعات): <a href="https://www.coursera.org/learn/master-motion-graphics-after-effects-create-animate">coursera.org</a></li>
<li>Almentor — Learn the Fundamentals of Adobe After Effects (2:32): <a href="https://almentor.net/en/courses/Learn-The-Fundamentals-Of-Adobe-After-Effects">almentor.net</a></li>
<li>Almentor — Fundamentals of Motion Graphics (2:24): <a href="https://www.almentor.net/en/courses/Learn-The-Fundamentals-of-Motion-Graphics">almentor.net</a></li>
<li>AUC School of Continuing Education — Motion Graphics Certificate (80 ساعة): <a href="https://sce.aucegypt.edu/programs/motion-graphics-certificate">sce.aucegypt.edu</a></li>
<li>Mahara-Tech (ITI): <a href="https://maharatech.gov.eg/mod/page/view.php?id=201">maharatech.gov.eg</a></li>
<li>UC San Diego Extended Studies — After Effects I: <a href="https://extendedstudies.ucsd.edu/courses/adobe-after-effects-i-introduction-to-motion-graphics-art-x405-87">extendedstudies.ucsd.edu</a></li>
<li>FIT New York — Motion Graphics: <a href="http://www.fitnyc.edu/academics/academic-divisions/ccps/noncredit/motion-graphics/program-outline.php">fitnyc.edu</a></li>
<li>VFS — Digital Design: <a href="https://vfs.edu/programs/digital-design">vfs.edu/programs/digital-design</a> · SCAD — BFA Motion Media Design: <a href="https://www.scad.edu/academics/programs/motion-media-design/degrees/bfa">scad.edu</a></li>
</ul><p class="note">الأرقام بتاعة المواقع زي ما كانت على صفحاتهم يوم 4 ديسمبر 2026. التغطية بتقيس المواضيع اللي اتشرحت، مش جودة الشرح ولا شكل الشاشة (لسه ماشفتهاش).</p></div>
</div></body></html>'''
open(OUT,'w',encoding='utf-8').write(H); print(OUT, exy, len(EX), doy, len(DO))
