"""One simple page per episode. e(n, title, idea, what, src, video, say[(line, picture)], need, words[(EN, meaning)], later, end, reel(moment, screen text), note)"""
P = {}
def e(n, t, idea, what, say, need, words, end, reel, src=None, vid=None, later=None, note=None):
    P[n] = dict(t=t, idea=idea, what=what, say=say, need=need, words=words, end=end, reel=reel, src=src or [], vid=vid, later=later, note=note)

e(1, "", "الهوا فيه مية مش شايفينها. ولما تلمس حاجة ساقعة بتتجمع نقط. الكوباية مش بتسرّب.",
  "نفس المية: كانت طايرة في الهوا، وبقت نقط.",
  [("مين حط المية دي من بره؟", "نقطة بتنزل"), ("لو من جوه، المنديل هيطلع أحمر", "كركديه ومنديل أبيض"), ("أبيض! يبقى جاية من الهوا", "المنديل من قريب")],
  "", [("Condensation", "تكاثف: مية الهوا بتبقى نقط")], "طب لو ده حصل فوق خالص، والكوباية هي السما؟", ("النقطة بتنزل على الكوباية", ""), src=["E1"], later="السما بتعرق؟")

GROUPS = [("أول مجموعة", 1, 1, "#2468D8")]      # (name, first episode, last episode, colour)
# the script is the only source for the title, the tools, the words he says and the reel text
import importlib as _i, re as _r
for _n, _x in P.items():
    _m = _i.import_module(f"ep{_n:02d}"); _t = " ".join(str(v) for _, q in _m.S for l in q for v in l)
    _x["t"], _x["need"], _x["reel"] = _m.T_, _m.NEED, (_x["reel"][0], _m.REEL_TEXT)
    _x["words"] = [w for w in _x["words"] if all(_r.search(_r.escape(p.strip()), _t, _r.I) for p in _r.split("،| و ", w[0]))]
