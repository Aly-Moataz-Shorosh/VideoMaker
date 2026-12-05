# mine hook-ish lines per topic from the srt (text only)
import re, json, sys
src = sys.argv[1]
txt = open(src, encoding='utf-8-sig').read()
blocks = re.split(r'\n\s*\n', txt.strip())
segs = []
for b in blocks:
    L = b.strip().split('\n')
    if len(L) < 3: continue
    m = re.match(r'(\d+):(\d+):(\d+),(\d+)', L[1])
    if not m: continue
    s = int(m[1])*3600 + int(m[2])*60 + int(m[3])
    segs.append((s, ' '.join(L[2:])))
json.dump(segs, open('work/shorts_plan/segs.json', 'w', encoding='utf-8'), ensure_ascii=False)
KW = ['غلط','خطأ','مشكل','سر ','خدع','أهم','اهم','الفرق','خلي بالك','خلّي بالك','حيل','بضغط','سحر','اجمد','أجمد','احلى','أحلى','النتيجة','محدش','كله بيغلط','ناس كتير','بسهولة','الحل','تريك','trick','هتصدق','عيب','بيبوظ','اتبوظ','تبوظ','شوف ازاي','ركز','نصيحة','انصح','لازم']
stats = json.load(open('work/claude_teaser/stats.json', encoding='utf-8'))['rows']
def f(x): x=int(x); return f'{x//3600}:{x%3600//60:02d}:{x%60:02d}'
for i, r in enumerate(stats[:56]):
    print(f"\n### {i+1} {r['label']} {f(r['s'])}-{f(r['e'])}")
    n = 0
    for s, t in segs:
        if r['s'] <= s < r['e'] and any(k in t for k in KW):
            print(f'  {f(s)} {t[:150]}'); n += 1
            if n >= 7: break
