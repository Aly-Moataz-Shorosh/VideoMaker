# Thumbnail prop of Ramadan ep 1: a laptop whose screen and keyboard are brass gears (transparent PNG).
#   blender -b --factory-startup -P ram_thumb.py -- --scene thumb --out <ABS dir> --res 1500 1300 --samples 64
import os
_s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ep1_scenes.py'), encoding='utf8').read(); exec(_s[:_s.index("def pointer(")])
sc.render.film_transparent = True; world((.60, .57, .54), .45); M = metals()
area((-6, -7, 7), (0, 0, 1), 3.2, 1500, (1, .93, .84)); area((7, -4, 3), (0, 0, 1), 2.6, 700, (1, .80, .62)); area((0, -9, 1), (0, 0, 1), 5, 420, (1, .97, .92)); area((-3, 5, 7), (0, 0, 2), 4, 900, (.80, .90, 1))
alu = mat('alu', '#C9CDD0', metal=.85, rough=.34); blk = mat('blk', '#0B0D0F', rough=.6); steel = M['steel']; copper = mat('copper', '#B8623A', metal=1, rough=.26)
W_, H_, D_ = 6.6, 4.3, 4.5      # screen width, screen height, base depth
root = bpy.data.objects.new('root', None); sc.collection.objects.link(root); lid = bpy.data.objects.new('lid', None); sc.collection.objects.link(lid); lid.parent = root; lid.location = (0, 0, .12); lid.rotation_euler = (math.radians(-14), 0, 0)
def put(o, p): o.parent = p; return o
def frame(w, h, t, d, m, p, loc, rot=(0, 0, 0)):      # an open frame of four bars
    for x, z, a, b in ((0, h / 2 - t / 2, w, t), (0, -h / 2 + t / 2, w, t), (-w / 2 + t / 2, 0, t, h), (w / 2 - t / 2, 0, t, h)): put(obj('fr', box(a, d, b), m, (loc[0] + x, loc[1], loc[2] + z), bevel=.05), p)
frame(W_, H_, .20, .20, alu, lid, (0, 0, H_ / 2)); put(obj('backp', box(W_ - .2, .06, H_ - .2), blk, (0, .30, H_ / 2)), lid)
def plain(R, Ro, n, x, z, y, m, p, a=0, flat=False, d=.26, hole=True):
    g, k = grown('g', (R, Ro, n, d), m, bevel=.014); k.value = 1; parts = [g, obj('h', cyl(R * .26, d + .22), M['dark'], rot=(math.pi / 2, 0, 0), bevel=.015), obj('c', cyl(R * .11, d + .32), m, rot=(math.pi / 2, 0, 0), bevel=.012)]
    if hole and R > .5:
        for i in range(5): q = 2 * math.pi * i / 5; parts.append(obj('ho', cyl(R * .17, d + .01), blk, (R * .62 * math.sin(q), 0, R * .62 * math.cos(q)), (math.pi / 2, 0, 0)))
    e = bpy.data.objects.new('e', None); sc.collection.objects.link(e)
    for o in parts: o.parent = e
    e.parent = p; e.location = (x, z, y) if flat else (x, y, z); e.rotation_euler = (math.radians(-90), 0, a) if flat else (0, a, 0); return e
# the screen: one digit wheel of the episode bursting out, plain wheels meshing round it
big, _ = digit_gear(M, 1); big.parent = lid; big.location = (.55, -.42, 2.35); big.scale = (1.02,) * 3; big.rotation_euler = (0, math.radians(8), 0)
for R, Ro, n, x, z, y, m, a in ((.98, 1.24, 14, -2.02, 3.02, -.12, copper, .1), (.72, .94, 12, -2.35, 1.15, -.22, M['brass'], .2), (.62, .82, 10, -.98, .86, .0, steel, .1), (.70, .92, 12, 2.72, 3.62, -.30, M['brass'], .05), (.66, .86, 11, 2.62, .98, -.14, copper, .3), (.42, .58, 9, -.62, 3.92, -.05, steel, .2), (.40, .54, 9, 1.60, .52, .05, M['brass'], 0)):
    plain(R, Ro, n, x, z, y, m, lid, a)
# the base: gears lying where the keys were
put(obj('base', box(W_, D_, .22), alu, (0, -D_ / 2, 0), bevel=.08), root); put(obj('well', box(W_ - .7, 2.5, .10), blk, (0, -1.62, .10)), root)
random.seed(8)
for j, y in enumerate((-.78, -1.56, -2.34)):
    for i in range(7):
        x = -2.55 + i * .85 + (.18 if j % 2 else -.05); m = (M['brass'], steel, copper)[(i * 2 + j) % 3]; plain(.30, .42, 9, x, y, .20, m, root, random.random(), True, .13, False)
put(obj('pad', box(1.9, 1.05, .03), mat('pad', '#AEB4B8', metal=.8, rough=.25), (0, -3.72, .125), bevel=.02), root)
root.rotation_euler = (0, 0, math.radians(-17)); cam((0, -17, 5.6), (-0.42, -1.0, 1.5), 61)
render(0, 'laptop.png')
