import json,collections
segs=json.load(open(r'C:/_working pc/motion-course-transcript/transcript.json',encoding='utf-8'))
END=35924.84
def t(s):
    p=[float(x) for x in s.split(':')]
    while len(p)<3: p=p+[0]
    return p[0]*3600+p[1]*60+p[2]
# (start, area, label)
T=[("0:00","concepts","تاريخ الجرافيك وخريطة مجالاته"),("0:14","concepts","الموشن جرافيك يعني إيه + أمثلة"),
("0:20","concepts","قواعد التصميم"),("0:23","concepts","البرامج والمراجع"),("0:26","concepts","الريزوليوشن والـ Aspect والطبقات والفريم ريت"),
("0:42:30","ui","واجهة After Effects"),("0:52","ui","إعداد الـ Composition"),("0:58","ui","الاستيراد والـ Preview"),
("1:03","ui","التايم لاين والطبقات"),("1:10","ui","الترانسفورم والـ Anchor Point"),
("1:19","anim","مشروع النحلة: الكي فريمز"),("1:46","anim","الـ Motion Path و Auto-Orient و Motion Blur"),
("2:01","export","الرندر"),("2:07","export","FFmpeg"),("2:14","practice","تاسك العربية + المراجعة"),
("2:30","assets","تجميع الماتريال: Raster و Vector"),("2:43","assets","فوتوشوب للموشن"),("3:20:47","assets","اليستريتور للموشن"),
("3:45","concepts","التحضير والألوان"),("3:49","anim","أنواع الكي فريم"),("4:02","anim","الـ Graph Editor"),("4:20","anim","Motion Blur"),
("4:24","practice","الخلاصة والتاسك"),("4:27:23","text","أنواع الطبقات والكتابة والعربي"),("4:50","effects","Effects & Presets"),
("4:59","text","Source Text والـ Guides"),("5:09","text","Typewriter والـ Range Selector"),("5:18:42","practice","مراجعة تاسك الطلبة"),
("5:20","text","Text Animators"),("5:44","anim","Parenting و Null Object"),("5:55:15","shapes","Solid و Shape و Pen Tool"),
("6:09","shapes","Auto Trace والمورف"),("6:25","shapes","Groups و Fill/Stroke و Gradient"),("6:42","shapes","Repeater و Path Operations"),
("6:49","breakdown","تفكيك شغلك: الأشكال"),("7:06","masks","Track Mattes"),("7:17","masks","Masks"),("7:25","breakdown","تفكيك شغلك: هاري بوتر 2013 وغيره"),
("7:40","audio","الصوت والـ Waveform"),("7:43:30","audio","السرعة و Time Remapping"),("7:48","character","Puppet و Rig و DUIK و RubberHose"),
("8:04","character","قوانين الأنيميشن والريفرنس والـ AI"),("8:17:30","vfx","الكروما Keylight"),("8:21","vfx","Roto Brush (و Mocha اتذكر بس)"),("8:29","vfx","الرسم على الفيديو Paint"),
("8:33","3d","طبقات 3D وكاميرا وإضاءة"),("8:48","3d","برامج وبلاجنز الـ 3D"),("9:00","export","Precompose و Media Encoder"),
("9:04","character","Lip Sync بالـ Expressions"),("9:22","finish","Blending Modes"),("9:27","finish","Layer Styles"),("9:32","finish","خطوات صناعة فيديو موشن + شغل الطلبة"),
("9:38","finish","البلاجنز"),("9:42","vfx","Content-Aware Fill"),("9:45","vfx","Tracking و 3D Camera Tracker"),("9:56","vfx","Stabilizer")]
T=[(t(a),b,c) for a,b,c in T]
rows=[]
for i,(s,a,l) in enumerate(T):
    e=T[i+1][0] if i+1<len(T) else END
    ss=[x for x in segs if s<=x['start']<e]
    words=sum(len(x['text'].split()) for x in ss); speech=sum(x['end']-x['start'] for x in ss)
    rows.append(dict(s=s,e=e,area=a,label=l,min=(e-s)/60,wpm=words/((e-s)/60),speech=speech/(e-s)))
area=collections.defaultdict(float)
for r in rows: area[r['area']]+=r['min']
# quiet minutes and weak minutes
qm=[];wm=[]
for m in range(int(END//60)+1):
    ss=[x for x in segs if m*60<=x['start']<m*60+60]
    sp=sum(x['end']-x['start'] for x in ss)
    if sp<25: qm.append(m)
    if ss and sum(x['avg_logprob'] for x in ss)/len(ss)<-0.9: wm.append(m)
words=sum(len(x['text'].split()) for x in segs)
json.dump(dict(rows=rows,area=area,quiet=qm,weak=wm,words=words),open(r'C:/Users/alymo/AppData/Local/Temp/claude/9fe89cca04943d40/0e218bab-e452-4d4a-9e54-762da67eb56f/scratchpad/stats.json','w',encoding='utf-8'),ensure_ascii=False)
for k,v in sorted(area.items(),key=lambda x:-x[1]): print(k,round(v,1))
print('words',words,'wpm',round(words/(END/60)))
print('quiet',len(qm),qm[:60]); print('weak',len(wm),wm[:60])
for r in sorted(rows,key=lambda r:r['wpm'])[:8]: print(round(r['wpm']),r['label'])
