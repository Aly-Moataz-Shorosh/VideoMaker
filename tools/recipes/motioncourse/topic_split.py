"""Topic-by-topic split of the motion course (Aly 2026-12-04: «يتقطعوا موضوع موضوع»).
Groups of the 56 analysed topics (stats.json rows, 1-based) -> one video each. Writes تقسيم_الموضوعات.md + topic_split.json."""
import json, sys
P = sys.argv[1]
D = json.load(open(P + '/work/claude_teaser/stats.json', encoding='utf-8'))
R = D['rows']; END = 35924.84
G = [  # (first row, last row, title)
 (1, 4, 'يعني إيه جرافيك وموشن جرافيك'), (5, 5, 'المصطلحات: الريزوليوشن والـ Aspect والفريم ريت'),
 (6, 10, 'واجهة After Effects وأول Composition'), (11, 12, 'أول أنيميشن: النحلة والكي فريمز'),
 (13, 15, 'الرندر والتصدير'), (16, 17, 'فوتوشوب للموشن'), (18, 18, 'اليستريتور للموشن'),
 (19, 23, 'الكي فريمز والـ Graph Editor'), (24, 25, 'الكتابة والعربي في After Effects'),
 (26, 29, 'تحريك الكتابة: Text Animators'), (30, 30, 'Parenting + Null Object'),
 (31, 32, 'Shape Layers: الـ Pen والمورف'), (33, 35, 'Shape Layers متقدم + تفكيك شغل حقيقي'),
 (36, 37, 'Track Mattes + Masks'), (38, 38, 'تفكيك شغل حقيقي: هاري بوتر 2013'),
 (39, 40, 'الصوت والسرعة: Time Remapping'), (41, 42, 'تحريك الشخصيات: DUIK + RubberHose'),
 (43, 45, 'الكروما والروتو والرسم على الفيديو'), (46, 48, 'الـ 3D في After Effects'),
 (49, 49, 'Lip Sync بالـ Expressions'), (50, 53, 'التشطيب: Blending + Layer Styles + بلاجنز'),
 (54, 56, 'Content-Aware + Tracking + Stabilizer')]
def h(s): s = int(round(s)); return '%d:%02d:%02d' % (s // 3600, s % 3600 // 60, s % 60)
out = []
for i, (a, b, t) in enumerate(G, 1):
    s = R[a - 1]['s']; e = R[b]['s'] if b < len(R) else END
    out.append({'n': i, 'title': t, 's': s, 'e': e, 'min': round((e - s) / 60, 1), 'rows': [a, b]})
assert all(out[i]['e'] == out[i + 1]['s'] for i in range(len(out) - 1)) and out[0]['s'] == 0
json.dump(out, open(P + '/work/claude_teaser/topic_split.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
mins = [o['min'] for o in out]
md = ['# تقسيم الكورس موضوع موضوع (اقتراح 4 ديسمبر 2026)', '',
      f'**{len(out)} فيديو**، كل فيديو موضوع واحد يتفرج لوحده. متوسط الفيديو {sum(mins)/len(mins):.0f} دقيقة '
      f'(أقصر {min(mins):.0f} وأطول {max(mins):.0f}). الأوقات من الـ MP3 والقطع النهائي على الموجة لما الفيديو يوصل.', '',
      '| # | الفيديو | من | لحد | المدة |', '|---|---|---|---|---|']
md += [f"| {o['n']} | {o['title']} | {h(o['s'])} | {h(o['e'])} | {o['min']:.0f} د |" for o in out]
open(P + '/تقسيم_الموضوعات.md', 'w', encoding='utf-8').write('\n'.join(md) + '\n')
print(len(out), mins)
