"""Writes output/episodes/video_NN.txt for the 25 course videos (format read by his reels-publisher: العناوين / الوصف / الكومنت المثبت,
one #hashtag line inside الوصف, no YouTube link, no posting order). Data = episodes.py.
Usage: python -X utf8 make_ep_txt.py <project dir>"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from episodes import EP, chapters, length, mmss

EP10 = (['الـ Graph Editor: ليه الحركة شكلها آلي؟ | كورس الموشن جرافيك 10',
         'خلي حركتك طبيعية في After Effects بالـ Graph Editor',
         'الـ Graph Editor والـ Motion Blur: أهم فيديو في الكورس'],
        'أهم موضوع في الكورس: ليه الحركة بتطلع شكلها آلي، وإزاي الـ Graph Editor بيرسم سرعة الحركة، ولما تعدّل المنحنى الحركة تبقى طبيعية. وبعدها الـ Motion Blur، والخلاصة، وتاسك: فيديو من فكرتك من 20 لـ 30 ثانية.',
        'جرب نفس الحركة مرة Linear ومرة بالـ Graph Editor، وقولي حسيت بالفرق؟',
        '#موشن_جرافيك #افتر_افكتس #AfterEffects #GraphEditor #كورس_مجاني #MotionGraphics')

P = pathlib.Path(sys.argv[1]); out = P / 'output/episodes'; out.mkdir(parents=True, exist_ok=True)
for v in range(1, 26):
    titles, about, pin, tags = EP10 if v == 10 else EP[v][4:8]
    assert all(len(t) <= 100 for t in titles), (v, [len(t) for t in titles])
    ch = '\n'.join(f'{t} {lab}' for t, lab in chapters(v))
    txt = (f"العناوين:\n" + '\n'.join(titles) + "\n\nالوصف:\n" + about + "\n"
           f"ده فيديو {v} من 25 في كورس الموشن جرافيك الكامل والمجاني بالمصري (10 ساعات على After Effects ومعاه فوتوشوب واليستريتور). "
           f"كل موضوع في فيديو لوحده، وبينزل فيديو يوم ويوم لأ. مدة الفيديو: {mmss(length(v))}.\n\n"
           f"في الفيديو ده:\n{ch}\n\n{tags}\n\nالكومنت المثبت:\n{pin}\n")
    (out / f'video_{v:02d}.txt').write_text(txt, encoding='utf-8')
print('25 txt ->', out)
