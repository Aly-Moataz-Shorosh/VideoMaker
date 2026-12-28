# Ramadan 2027 ep 1, second set (2026-12-28). Same helpers as ram_scenes.py.  blender -b --factory-startup -P ep1_scenes.py -- --scene gear2|wheels|... --out <ABS dir> --start a --end b [--step n] [--res w h] [--samples n]
# Every mechanical move is computed from the contact point, never eased by eye (Aly's note S12: the hand moved against the gear and never touched it).
import os, sys
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ram_scenes.py'), encoding='utf8').read(); exec(_src[:_src.index("if A.scene ==")])
import mathutils
sc.eevee.taa_render_samples = A.samples; sc.render.image_settings.compression = 40
def studio():
    world((.62, .60, .58), .32); g = mat('bg', '#CFCAC1', rough=.95); obj('wall', box(60, .1, 40), g, (0, 3.2, 0)).visible_camera = False; sc.render.film_transparent = True      # S26: he stays in the room, the white comes and goes in Remotion
    area((-5, -6, 6), (0, 0, 0), 3.2, 900, (1, .95, .88)); area((7, -3, -1), (0, 0, 0), 2.4, 260, (.82, .9, 1)); area((0, 1.5, 8), (0, 3.2, 0), 6, 420, (1, .98, .95)); area((-8, -8, 2.5), (0, 0, 0), 4, 650, (1, .93, .84))
def metals(): return dict(brass=mat('brass', '#D6A04A', metal=1, rough=.2, bump=.02, scale=60), dark=mat('dark', '#2A2623', metal=.9, rough=.35), red=mat('red', '#C2301F', rough=.28, coat=.6), steel=mat('steel', '#B9C0C4', metal=1, rough=.28), enamel=mat('enamel', '#122029', rough=.55), ivory=mat('ivory', '#FBF6EA', rough=.7, emit=.55))
def capsules(name, segs, m, res=.035):      # one smooth organic body out of (p, q, r0, r1) pieces
    mb = bpy.data.metaballs.new(name); mb.resolution = res; mb.render_resolution = res; mb.threshold = .6; o = bpy.data.objects.new(name, mb); sc.collection.objects.link(o)
    for p, q, r0, r1 in segs:
        p, q = Vector(p), Vector(q); n = max(2, int((q - p).length / (min(r0, r1) * .32)) + 1)
        for i in range(n): t = i / (n - 1); e = mb.elements.new(type='BALL'); e.co = p.lerp(q, t); e.radius = (r0 + (r1 - r0) * t) * 1.62; e.stiffness = 2.2
    bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); r = bpy.data.objects.new(name, me); me.materials.clear(); me.materials.append(m); sc.collection.objects.link(r)
    for f in me.polygons: f.use_smooth = True
    s = r.modifiers.new('s', 'SMOOTH'); s.iterations = 4; s.factor = .5; return r
def hand():      # right hand, index finger pointing down, tip at the origin, nail to the camera (-Y), black sleeve like his
    skin = mat('skin', '#C48A66', rough=.48, bump=.10, scale=22, mix='#B87A58'); p = next(n for n in skin.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); p.inputs['Subsurface Weight'].default_value = .18; p.inputs['Subsurface Radius'].default_value = (.12, .05, .03); p.inputs['Subsurface Scale'].default_value = .25
    root = bpy.data.objects.new('hand', None); sc.collection.objects.link(root); S = [((0, 0, .17), (0, .02, .62), .165, .185), ((0, .02, .62), (.01, 0, 1.12), .188, .205), ((.01, 0, 1.12), (.03, -.04, 1.78), .20, .235)]
    for i, (x, z) in enumerate(((.43, 1.86), (.80, 1.90), (1.12, 2.02))): r = (.225, .215, .19)[i]; S += [((x, -.03, z), (x - .02, -.10, z - .46), r, r * .95), ((x - .02, -.06, z - .46), (x - .03, .34, z - .52), r * .92, r * .85), ((x - .03, .36, z - .50), (x - .02, .42, z - .10), r * .85, r * .8)]
    S += [((.1, .05, 2.0), (.95, .06, 2.15), .30, .28), ((.2, .08, 2.4), (.85, .08, 2.45), .34, .32), ((.3, .1, 2.8), (.72, .1, 2.85), .33, .31), ((.45, .12, 3.1), (.52, .14, 4.3), .37, .40), ((-.02, .16, 2.55), (-.30, .26, 2.0), .24, .21), ((-.30, .26, 2.0), (-.20, .34, 1.50), .20, .175)]
    b = capsules('skin', S, skin); nail = mat('nail', '#E3B49B', rough=.22, coat=.5); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=20, radius=1); bmesh.ops.scale(bm, vec=(.118, .05, .165), verts=bm.verts); n = obj('nail', bm, nail, (0, -.150, .235), (.10, 0, 0), smooth=True)
    sl = obj('sleeve', cyl(.56, 2.6, 64, .60), mat('knit', '#0E0F11', rough=.95, bump=.6, scale=26), (.50, .14, 4.55), (0, .02, 0), smooth=False, bevel=.06); cu = obj('cuff', cyl(.585, .34), mat('knit2', '#131417', rough=.95, bump=.8, scale=40), (.49, .14, 3.36), (0, .02, 0), bevel=.07)
    for q in (b, n, sl, cu): q.parent = root
    return root
def spring(turns, r, w, m):      # unit height along Z, squeezed by scale
    c = bpy.data.curves.new('sp', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = w; s = c.splines.new('POLY'); N = turns * 24; s.points.add(N)
    for i in range(N + 1): a = 2 * math.pi * i / 24; s.points[i].co = (r * math.cos(a), r * math.sin(a), i / N, 1)
    c.materials.append(m); o = bpy.data.objects.new('sp', c); sc.collection.objects.link(o); return o
def digit_gear(M, order=1, y=0, driven=False):      # ten teeth, ten digits; order = +1 digits go clockwise, -1 the other way
    piv = bpy.data.objects.new('piv', None); sc.collection.objects.link(piv); G, key = (grown('gear', (1.30, 1.80, 10, .34, 0, .36), M['brass'], bevel=.014) if driven else grown('gear', (1.42, 1.80, 10, .34), M['brass'], bevel=.018)); key.value = 1
    parts = [G, obj('hub', cyl(.34, .62), M['dark'], rot=(math.pi / 2, 0, 0), bevel=.02), obj('cap', cyl(.13, .74), M['brass'], rot=(math.pi / 2, 0, 0), bevel=.02)]
    for r, w in ((.58, .02), (1.24, .014)):
        bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=w, major_segments=96, minor_segments=10, rotation=(math.pi / 2, 0, 0), location=(0, -.172, 0)); t = bpy.context.object; t.data.materials.append(M['dark']); parts.append(t)
        for q in t.data.polygons: q.use_smooth = True
    ring = bmesh.new(); vs = [[ring.verts.new((r * math.sin(2 * math.pi * i / 128), yy, r * math.cos(2 * math.pi * i / 128))) for i in range(128)] for r, yy in ((.59, -.172), (1.23, -.172))]
    for i in range(128): j = (i + 1) % 128; ring.faces.new((vs[0][i], vs[0][j], vs[1][j], vs[1][i]))
    bmesh.ops.recalc_face_normals(ring, faces=ring.faces); parts.append(obj('enamel', ring, M['enamel']))
    for i in range(10): a = order * 2 * math.pi * i / 10; parts.append(text(str(i), .42, M['ivory'], (.95 * math.sin(a), -.176, .95 * math.cos(a)), (math.pi / 2, a, 0), font=FONT))
    for p in parts: p.parent = piv
    piv.location.y = y; return piv, key
def pointer(M, x=0):
    bm = bmesh.new(); v = [bm.verts.new(q) for q in ((-.16, -.09, .34), (.16, -.09, .34), (0, -.09, 0), (-.16, .09, .34), (.16, .09, .34), (0, .09, 0))]
    for q in ((0, 1, 2), (5, 4, 3), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)): bm.faces.new([v[i] for i in q])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return obj('ptr', bm, M['red'], (x, -.2, 1.92), bevel=.015)
RX, LT, HT, REST = -2.15, .53, .06, .96      # Aly (2026-12-28): the pusher must not hit the tooth on its way back. The rod stands clear of the teeth; a hinged tongue pushes going down and folds going up, like a ratchet pawl.
FL = math.radians(6.6); topz = lambda k: 1.72 * math.cos(math.radians(288 - 36 * k) + FL); Z1 = topz(1) + HT
def turn_of(pr):      # gear turn (0..1 tooth) that follows from how far the rod is pressed (0..1)
    z = REST + (Z1 - REST) * pr - HT
    return 0 if z >= topz(0) else max(0, min(1, (math.degrees(math.acos(max(-1, min(1, z / 1.72)))) - 65.4) / 36))
_tooth = [(r * math.sin(math.radians(a)), r * math.cos(math.radians(a))) for a, r in [(288 - 9 + 4.0 * i / 6, 1.42 + .37 * i / 6) for i in range(7)] + [(283.5 + 9 * i / 8, 1.80) for i in range(9)] + [(293 + 4.0 * i / 6, 1.79 - .37 * i / 6) for i in range(7)]]
def fold(z):      # smallest fold of the tongue (radians, down) that keeps it off the standing tooth while the rod climbs
    for k in range(0, 116, 1):
        q = math.radians(k); ux, uz = math.cos(q), -math.sin(q); ok = True
        for x, y in _tooth:
            dx, dz = x - RX, y - z; l = max(0, min(LT, dx * ux + dz * uz)); w = HT * (1 - .35 * l / LT) + .012
            if math.hypot(dx - l * ux, dz - l * uz) < w: ok = False; break
        if ok: return q
    return math.radians(115)
class Button:      # finger -> button -> rod -> tongue -> tooth
    def __init__(s, M, side=-1):
        s.side = side; s.root = bpy.data.objects.new('push', None); sc.collection.objects.link(s.root); s.L = 1.90; S = -side
        s.rod = obj('rod', cyl(.075, s.L + .30), M['steel'], (0, 0, s.L / 2 - .10), bevel=.01); s.cap = obj('cap', cyl(.27, .20), M['red'], (0, 0, s.L + .16), bevel=.05); s.col = obj('col', cyl(.20, .05), M['steel'], (0, 0, s.L + .03), bevel=.01)
        s.fork = obj('fork', box(.24, .34, .26), M['steel'], (0, 0, 0), bevel=.03); s.stop = obj('stop', box(.13, .26, .09), M['steel'], (S * .16, 0, .13), bevel=.02); s.pin = obj('pin', cyl(.06, .46), M['brass'], (0, 0, 0), rot=(math.pi / 2, 0, 0), bevel=.01)
        bm = bmesh.new(); v = [bm.verts.new(q) for q in [(x, y, z) for y in (-.13, .13) for x, z in ((0, -HT), (LT * .93, -HT * .85), (LT, -HT * .2), (LT * .95, HT * .65), (0, HT))]]
        bm.faces.new(v[:5]); bm.faces.new(v[5:][::-1])
        for i in range(5): bm.faces.new((v[i], v[5 + i], v[5 + (i + 1) % 5], v[(i + 1) % 5]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); s.tongue = obj('tongue', bm, M['red'], bevel=.012); s.tongue.scale.x = S; s.coil = spring(3, .085, .012, M['brass']); s.coil.rotation_euler = (math.pi / 2, 0, 0); s.coil.scale = (1, 1, .16); s.coil.location = (0, -.17, 0)
        for q in (s.rod, s.cap, s.col, s.fork, s.stop, s.pin, s.tongue, s.coil): q.parent = s.root
        x = RX * -side if side > 0 else RX; s.x = x; s.guide = obj('guide', box(.50, .40, .16), M['brass'], (x, 0, 1.32), bevel=.03); s.arm = obj('arm', box(.16, .16, 1.0), M['brass'], (x + side * .30, .42, 1.5), bevel=.03); s.sp = spring(7, .15, .017, M['steel']); s.hand = hand(); s.hand.rotation_euler = (math.radians(-8), math.radians(24 * side), 0); s.q = 0
    def set(s, pr, up, near, touch):      # pr = pressed 0..1; up = True while the rod climbs home (the gear stands still)
        z = REST + (Z1 - REST) * pr; want = fold(z) if up else 0; s.q = want if want > s.q else max(want, s.q - .55); s.root.location = (s.x, 0, z); s.tongue.rotation_euler = (0, s.q if s.side < 0 else -s.q, 0)
        g = 1.40; ct = z + s.L + .26; s.sp.location = (s.x, 0, g); s.sp.scale = (1, 1, max(.10, z + s.L - g)); s.hand.location = (s.x + s.side * (.02 + (1 - near) * 1.6), -.02, ct - .02 + (1 - touch) * .42 + (1 - near) * 3.4); return ct
if A.scene == 'gear2':
    studio(); M = metals(); fr = area((1.5, -13, 2.5), (0, 0, 0), 9, 850, (1, .93, .82)); fr.data.diffuse_factor = 0; sweep = area((-7, -3.4, 2.4), (0, 0, 0), .8, 700, (1, 1, 1), sy=5)
    for x in (-3.4, 4.6): obj('flag', box(1.2, .05, 7), mat('blk', '#0C0B0A', rough=1), (x, -9.4, 0)).visible_camera = False
    piv, key = digit_gear(M); ptr = pointer(M); B = Button(M); C = cam((0, -10.6, 0), (0, 0, 0), 47); track = {}; T1, T2 = (173, 181), (200, 208)
    for f in range(A.start, A.end, A.step):
        key.value = back((f - 74) / 26); e = ea(f, 96, 170); look(C, (-2.6 * e, -10.6 - .9 * e, 1.6 * e), (-.25 * e, 0, .95 * e)); C.data.lens = 47 - 9 * e
        def press(q):      # 0..1 pressed at frame q
            for (a, b) in (T1, T2):
                if a - 6 <= q <= b + 1: return sm((q - a + 6) / (b - a + 6)), False, a
                if b + 1 < q <= b + 15: return 1 - sm((q - b - 1) / 14), True, a
            return 0, False, 0
        pr, up, a_ = press(f); k = turn_of(pr) if not up else 0      # on the way up the turn is already counted in nt: 1 here made the digit jump to 2 and back for three frames (194-196), where the first return overlaps the second press
        nt = (1 if f > T1[1] + 1 else 0) + (1 if f > T2[1] + 1 else 0); gt = nt + (k if (T1[0] - 6 <= f <= T1[1] + 1 or T2[0] - 6 <= f <= T2[1] + 1) else 0); piv.rotation_euler = (0, -gt * math.pi / 5, 0)
        sweep.location.x = -7 + 12 * ea(f, 40, 165); sweep.rotation_euler = (-Vector(sweep.location)).to_track_quat('-Z', 'Y').to_euler()
        arr = ea(f, 128, 156); tch = max(ea(f, T1[0] - 14, T1[0] - 6) * (1 - ea(f, T1[1] + 2, T1[1] + 8)), ea(f, T2[0] - 10, T2[0] - 6) * (1 - ea(f, T2[1] + 2, T2[1] + 10))); B.set(pr, up, arr, tch); rise = 1 - ea(f, 112, 140)
        for q in (B.guide, B.arm): q.location.z = (1.32 if q is B.guide else 1.5) + rise * 4
        B.root.location.z += rise * 4; B.sp.location.z += rise * 4; ptr.location.z = 1.92 + (1 - ea(f, 118, 132)) * 2.6
        bpy.context.view_layer.update(); P = lambda q: [round(c, 1) for c in ((lambda n: (n.x * A.res[0], (1 - n.y) * A.res[1]))(w2c(sc, C, Vector(q))))]
        track[f] = dict(c=P((0, -.17, 0)), r=P((1.42, -.17, 0)), tip=P((1.8 * math.sin(math.pi / 5 * 2), -.17, 1.8 * math.cos(math.pi / 5 * 2))), ptr=P((0, -.2, 2.26))); render(f)
    if A.json: json.dump(track, open(A.json, 'w'))
P2 = lambda C, q: [round(c, 1) for c in ((lambda n: (n.x * A.res[0], (1 - n.y) * A.res[1]))(w2c(sc, C, Vector(q))))]
def pw(t, K):      # piecewise linear
    if t <= K[0][0]: return K[0][1]
    for (a, x), (b, y) in zip(K, K[1:]):
        if t <= b: return x + (y - x) * (t - a) / (b - a)
    return K[-1][1]
_last = {}
def rend(f, state):      # a frame whose state did not change is copied, not rendered again
    p = os.path.join(A.out, '%04d.png' % f); st = repr(state)
    if _last.get('s') == st and os.path.exists(_last['p']): import shutil; shutil.copyfile(_last['p'], p); _last['p'] = p      # always from the frame just before, so older pictures can be packed away while it runs
    else: render(f); _last.update(s=st, p=p)
D, RL = 3.66, 2.10      # Aly, S27: the long tooth really goes in between two teeth (.24 deep), and one pass turns the next wheel by exactly one digit: deeper would push it further than one
def _pt(r, b, dq): q = math.radians(b + dq); return -D + r * math.sin(q), r * math.cos(q)
def _pen(b, a):      # how far the driven tooth is inside the long tooth
    u, n = (math.sin(a), math.cos(a)), (-math.cos(a), math.sin(a)); m = 0
    for x, z in [_pt(1.30 + .5 * i / 24, b, k * (6.48 - 3.6 * i / 24)) for k in (1, -1) for i in range(25)] + [_pt(1.8, b, k * .7) for k in range(-4, 5)]:
        al = x * u[0] + z * u[1]
        if 1.2 < al < RL: m = max(m, (.075 if al <= 1.5 else .075 - .045 * (al - 1.5) / (RL - 1.5)) - abs(x * n[0] + z * n[1]))
    return m
_c = []; _b = 108
for _i in range(121):
    while _pen(_b, math.radians(252 + 36 * _i / 120)) > .028 and _b > 60: _b -= .05
    _c.append(min(1, (108 - _b) / 36))
def contact(u): u = max(0, min(1, u)) * 120; i = min(119, int(u)); return _c[i] + (_c[i + 1] - _c[i]) * (u - i)
if A.scene in ('wheels35', 'wheels36'):
    studio(); M = metals(); fr = area((-1.5, -13, 2.5), (-2, 0, 0), 9, 850, (1, .93, .82)); fr.data.diffuse_factor = 0; three = A.scene == 'wheels36'; W = []
    for i in range(3 if three else 2):
        piv, key = digit_gear(M, -1 if i % 2 == 0 else 1, 0, i > 0); piv.location = (-D * i, -.34 * i, 0); pt = pointer(M, -D * i); pt.location.y = -.2 - .34 * i
        lt = bpy.data.objects.new('lt', None); sc.collection.objects.link(lt); lt.location = (-D * i, -.34 * (i + 1), 0); parts = []
        if i < (2 if three else 1) or not three and i == 0:
            bm = bmesh.new(); pr = [(-.13, 1.30), (.13, 1.30), (.075, 1.5), (.030, RL), (-.030, RL), (-.075, 1.5)]; v = [bm.verts.new((x, y, z)) for y in (-.14, .16) for x, z in pr]; bm.faces.new(v[:6]); bm.faces.new(v[6:][::-1]); [bm.faces.new((v[j], v[6 + j], v[6 + (j + 1) % 6], v[(j + 1) % 6])) for j in range(6)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces); t = obj('long', bm, M['red'], bevel=.012); d = obj('bolt', cyl(.055, .36), M['steel'], (0, 0, 1.40), rot=(math.pi / 2, 0, 0), bevel=.01)
            for q in (t, d): q.parent = lt
            parts = [t, d]
        W.append((piv, lt, pt, parts, key))
    B = Button(M, 1); track = {}; C = cam((0, -12, 0), (0, 0, 0), 40)
    if three: ST = [(.55, .12), (.75, .12), (.95, .11), (1.1, .11), (1.22, .11), (1.34, .11), (1.46, .11), (1.58, .11), (1.72, .12), (3.95, .75)]; RUN = [(7.5, 10), (9.3, 19.4), (11.4, 90), (12.9, 99)]; END = (14.1, 1.15, 99)
    else: ST = [(t, .22) for t in (21.4, 21.8, 22.2, 22.65, 22.95, 23.2, 23.45, 23.7, 24.02)] + [(25.35, .9)]; RUN = [(28.0, 10), (29.6, 19)]; END = (29.85, .8, 19)
    def count(t):
        c = sum(turn_of(sm((t - a) / d)) for a, d in ST)
        if t >= RUN[0][0]: c = pw(t, RUN)
        if t >= END[0]: c = END[2] + turn_of(sm((t - END[0]) / END[1]))
        return c
    for f in range(A.start, A.end, A.step):
        t = f / 30; c = count(t); dem = 0 if three else 10 * sm((t - 9.4) / 2.5); u = c - math.floor(c + 1e-6); n = math.floor(c + 1e-6)
        b = n // 10 + (contact(u) if n % 10 == 9 else 0); ub = b - math.floor(b + 1e-6); nb = math.floor(b + 1e-6); cc = nb // 10 + (contact(ub) if nb % 10 == 9 else 0); ang = [c + dem, b, cc]
        arr = 1 if three else sm((t - 14.4) / 1.3); grow = 1 if three else back((t - 2.7) / .8); show = 1 if three else sm((t - 2.0) / .5)
        for i, (piv, lt, pt, parts, key) in enumerate(W):
            s = 1 if i % 2 == 0 else -1; r = s * ang[i] * math.pi / 5; piv.rotation_euler = (0, r, 0); lt.rotation_euler = (0, s * math.radians(36 * ang[i] - 72), 0) if i % 2 == 0 else (0, math.radians(-36 * ang[i] - 108), 0)
            for q in parts: q.scale = (1, 1, 1)
            if parts and i == 0 and not three: parts[0].scale.z = max(.02, min(1.05, grow)); parts[0].location.z = 1.30 * (1 - max(.02, min(1.05, grow))); parts[0].hide_render = grow <= 0; parts[1].hide_render = show <= 0
            if i == 1 and not three: dx = -(1 - arr) * 5; piv.location.x = -D + dx; lt.location.x = -D + dx; pt.location.x = -D + dx; piv.rotation_euler.y += (1 - arr) * 1.9
        # the finger presses for every counted step he says; in the fast part it is away
        near = 1 - (sm((t - (6.9 if three else 27.4)) / .6) - sm((t - (12.9 if three else 40)) / .8)); a0 = [q for q in ST + [END[:2]] if t >= q[0] - .12]; turn = bk = touch = 0
        pr, up = 0, False
        if a0 and near > .5:
            s0, d0 = a0[-1][:2]; k = (t - s0) / d0; gapn = min([q[0] for q in ST + [END[:2]] if q[0] > s0] + [99]) - s0 - d0; rb = min(.40, max(.05, gapn * .7)); kb = (t - s0 - d0) / rb; up = kb > 0; pr = sm(k) if k <= 1 else 1 - sm(kb); touch = 1 if 0 <= k and kb <= .15 else max(0, 1 + (t - s0) / .12) if k < 0 else max(0, 1 - (kb - .15) / .8)
        B.set(max(0, pr), up, near, touch); pan = 0 if three else sm((t - 13.6) / 2.2); X = -D if three else pw(pan, [(0, .35), (1, -1.55)]); Y = -18.6 if three else -13.6 - 4.4 * pan; zz = .95 if three else .85
        if three: k = sm((t - 13.2) / .9) * (1 - sm((t - 16.2) / 1.2)); X += (-D * 1.0 + .1 - X) * k * .75; Y += 6.4 * k; zz -= .55 * k
        else: k = sm((t - 24.4) / .8) * (1 - sm((t - 27.2) / 1.0)); X += (-D / 2 - X) * k * .8; Y += 6.6 * k; zz -= .55 * k
        look(C, (X - 1.6, Y, 1.7), (X, 0, zz)); bpy.context.view_layer.update(); track[f] = dict(p=[P2(C, (w[2].location.x, -.2, 2.3)) for w in W], g=[P2(C, (w[0].location.x, -.2, 0)) for w in W], r=P2(C, (1.8, -.2, 0)), t=P2(C, tuple(W[0][1].matrix_world @ Vector((0, 0, RL)))), n=[n % 10, nb % 10, math.floor(cc + 1e-6)], c=round(c, 3))
        rend(f, (round(c + dem, 4), round(arr, 4), round(grow, 4), round(show, 3), round(near, 3), round(pr, 3), up, round(B.q, 3), round(touch, 3), round(X, 4), round(Y, 4)))
    if A.json: json.dump(track, open(A.json, 'w'))
def grid_mesh(cells, n, s, z=0):      # quads of a printed picture / a sheet with holes
    bm = bmesh.new(); V = {}
    def v(i, j):
        if (i, j) not in V: V[i, j] = bm.verts.new(((i / n - .5) * s, (.5 - j / n) * s, z))
        return V[i, j]
    for i, j in cells: bm.faces.new((v(i, j), v(i, j + 1), v(i + 1, j + 1), v(i + 1, j)))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for q in bm.faces:
        if q.normal.z < 0: q.normal_flip()
    return bm
SEVEN = '............|............|..########..|..########..|........##..|.......##...|......##....|......##....|.....##.....|.....##.....|.....##.....|............'.split('|')
TREE = '............|.....##.....|...######...|..########..|.##########.|.##########.|..########..|...######...|.....##.....|.....##.....|....####....|............'.split('|')
on = lambda P: [(i, j) for j, r in enumerate(P) for i, c in enumerate(r) if c == '#']
off = lambda P: [(i, j) for j, r in enumerate(P) for i, c in enumerate(r) if c != '#']
if A.scene in ('stencil', 'stencil2'):      # white paper, a sheet with holes, an ink pad. 0 = 1513.4 s
    studio(); M = metals(); bpy.data.objects['wall'].location = (0, 9, 0); table = obj('table', box(60, 60, .2), mat('tb', '#B9C2C4', rough=.7), (0, 0, -.1)); table.visible_camera = False; paper = mat('paper', '#F4F7F7', rough=.9); ink = mat('ink', '#C2301F', rough=.55); card = mat('card', '#39474D', rough=.6); pad = mat('pad', '#7E1A12', rough=.95, bump=.4, scale=30); auto = A.scene == 'stencil2'
    n = 12; s = 3.0; NP = 12; papers = []
    def sheet_with_holes(P):
        o = obj('sheet', grid_mesh(off(P), n, s), card); so = o.modifiers.new('s', 'SOLIDIFY'); so.thickness = .05; fr = [obj('fr', box(s + .5, .27, .052), card, (0, y, .025)) for y in (s / 2 + .125, -s / 2 - .125)] + [obj('fr', box(.27, s + .02, .052), card, (x, 0, .025)) for x in (s / 2 + .125, -s / 2 - .125)]; r = bpy.data.objects.new('h', None); sc.collection.objects.link(r)
        for q in [o] + fr: q.parent = r
        return r
    s7, st = sheet_with_holes(SEVEN), sheet_with_holes(TREE); block = obj('block', box(s * .96, s * .96, .35), pad, bevel=.04); back_ = obj('back', box(s * .96, s * .96, .22), M['brass'], bevel=.04); stem = obj('stem', cyl(.16, 2.6), M['steel'])
    for i in range(NP):
        p = obj('p', box(s + .15, s + .15, .012), paper, (0, 0, .01)); a = obj('a', grid_mesh(on(SEVEN), n, s, .009), ink); b = obj('b', grid_mesh(on(TREE), n, s, .009), ink); a.parent = p; b.parent = p; papers.append((p, a, b))
    gear_, k_ = grown('g', (1.15, 1.45, 14, .25), M['brass'], (3.1, 0, 3.1), .015); k_.value = 1; pin = obj('pin', cyl(.12, .5), M['red'], rot=(math.pi / 2, 0, 0), bevel=.02); link = obj('link', box(1, .10, .16), M['steel'], bevel=.02); beam = obj('beam', box(3.4, .16, .18), M['steel'], bevel=.03); C = cam((4.6, -9.2, 7.4), (0, 0, .5), 44); track = {}
    # press times: he says "down with the ink, lift, the 7 passed exactly, the next, the next, the next"
    PR = [(22.0, 23.1, 23.9)] + [(25.35 + .32 * i, 25.52 + .32 * i, 25.62 + .32 * i) for i in range(4)] + [(33.3, 34.0, 34.6)] if not auto else [(1.0 + 1.35 * i, 1.35 + 1.35 * i, 1.75 + 1.35 * i) for i in range(9)]
    for f in range(A.start, A.end, A.step):
        t = f / 30; done = sum(t >= q[1] for q in PR); cur = sum(t >= q[2] + (.06 if q[2] - q[0] < 1.2 else .7) for q in PR); down = max([sm((t - a) / (b - a)) * (1 - sm((t - b - .02) / (c - b))) for a, b, c in PR] + [0]); sh = 0 if auto else 1 - sm((t - 15.0) / 1.0); app = 1 if auto else sm((t - .9) / .8); sapp = 1 if auto else sm((t - 1.3) / .9); hol = 1 if auto else sm((t - 4.6) / .5); ispad = 1 if auto else sm((t - 17.3) / .9); swap = 0 if auto else sm((t - 31.6) / .9)
        gap = .10 + (0 if auto else .9 * sh); s7.location = (-swap * 6.5, 0, gap); s7.hide_render = sapp <= 0; s7.location.z += (1 - sapp) * 4; st.location = ((1 - swap) * 6.5, 0, gap); vis = swap > 0
        for q in st.children: q.hide_render = not vis
        for q in s7.children: q.hide_render = sapp <= 0
        z = 2.15 - 1.76 * down + (1 - ispad) * 4; block.location = (0, 0, z); back_.location = (0, 0, z + .28); stem.location = (0, 0, z + 1.6)
        for i, (p, a, b) in enumerate(papers):      # paper i lies under the sheet while cur == i, then slides out to the pile
            k = min([1] + [sm((t - (PR[i][2] + (.0 if PR[i][2] - PR[i][0] < 1.2 else .55))) / (.18 if PR[i][2] - PR[i][0] < 1.2 else .7))]) if i < len(PR) else 0; inn = 1 if i == 0 else (sm((t - PR[i - 1][2] - (.02 if PR[i - 1][2] - PR[i - 1][0] < 1.2 else .7)) / (.18 if PR[i - 1][2] - PR[i - 1][0] < 1.2 else .7)) if i <= len(PR) else 0)
            col = i if auto else (0 if i < len(PR) - 1 else 1); p.location = (-3.75 * k - (1 - inn) * -7 - .06 * (i % 3) * k, (.10 * ((i * 7) % 5 - 2)) * k - 0.0, .008 + (.014 * i if k > .02 else 0) + .25 * math.sin(math.pi * k)); p.rotation_euler = (0, 0, .05 * ((i * 5) % 7 - 3) * k); vis = (inn > .001) and app > 0; p.hide_render = not vis; p.scale = (1, 1, 1)
            if i == 0 and not auto: p.location.y -= (1 - app) * 7
            pr = i < len(PR) and t >= PR[i][1]; tr = (not auto and i == len(PR) - 1); a.hide_render = not (pr and not tr and vis); b.hide_render = not (pr and tr and vis)
        ga = 1 if auto else 0
        for q in (gear_, pin, link, beam): q.hide_render = not ga
        if ga:
            ph = 0      # crank angle from the pad height, so the link always reaches the beam
            cyc = (t - PR[0][0]) / 1.35 if t > PR[0][0] else 0; th = 2 * math.pi * min(cyc, len(PR)); h = .88 * math.cos(th); z = 1.27 + h; block.location.z = z; back_.location.z = z + .28; stem.location.z = z + 1.6; gear_.rotation_euler = (0, th, 0); c0 = Vector((3.1, -.22, 3.1)); r_ = .88; pz = Vector((c0.x + r_ * math.sin(th), -.22, c0.z + r_ * math.cos(th))); pin.location = pz; bz = z + 1.75; beam.location = (1.55, -.0, bz); e1 = Vector((3.1, -.22, bz)); d = e1 - pz; link.location = (pz + e1) / 2; link.scale = (max(d.length, .05), 1, 1); link.rotation_euler = (0, -math.atan2(d.z, d.x), 0); beam.location.y = -.1
            down_t = [PR[0][0] + 1.35 * (i + .5) for i in range(len(PR))]
            for i, (p, a, b) in enumerate(papers): pr = i < len(PR) and t >= down_t[i]; a.hide_render = not (pr and not p.hide_render); b.hide_render = True
        look(C, (4.6 - .9 * sm(t / 30), -9.2, 7.4), (-.55 if not auto else .1, 0, .45 if not auto else 1.2)); C.data.lens = 40 if not auto else 36
        if not auto and hol < 1:
            for q in s7.children:
                if q.name.startswith('sheet'): q.modifiers[0].thickness = .05
        track[f] = dict(p=P2(C, (0, 0, .1)), pile=P2(C, (-3.75, 0, .1))); rend(f, [tuple(round(v, 3) for v in q.location) + (q.hide_render,) for q in bpy.data.objects if q.type == 'MESH'] + [round(C.location.x, 3)])
    if A.json: json.dump(track, open(A.json, 'w'))

if A.scene == 'rods':      # five threads, five rods, needles, a card. 0 = 1636 s
    studio(); M = metals(); bpy.data.objects['wall'].location = (0, 12, 0); world((.60, .62, .64), .42); thr = mat('thr', '#F4F8F9', rough=.8); hot = mat('hot', '#E0872F', rough=.7); wood = mat('wood', '#8A5A34', rough=.55, bump=.25, scale=5, mix='#6B4325'); cardm = mat('cardm', '#F1F4F4', rough=.85); red = M['red']; N = 5; X = [(i - 2) * 1.05 for i in range(N)]; track = {}
    def tube(name, r, m, n):
        c = bpy.data.curves.new(name, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 5; s_ = c.splines.new('POLY'); s_.points.add(n - 1); c.materials.append(m); o = bpy.data.objects.new(name, c); sc.collection.objects.link(o); return o
    def path(o, P):
        for q, p in zip(o.data.splines[0].points, P): q.co = (*p, 1)
    warp = [tube('w%d' % i, .07, thr, 15) for i in range(N)]; rods = []; needles = []; cranks = []
    beam1, beam2 = obj('b1', box(7, .35, .35), wood, (0, -3.5, -.05), bevel=.05), obj('b2', box(7, .35, .35), wood, (0, 3.6, -.05), bevel=.05); rail = obj('rail', box(6.6, .22, .22), wood, (0, -.62, 2.35), bevel=.03)
    for x in X:
        r = bpy.data.objects.new('r', None); sc.collection.objects.link(r); a = obj('rod', cyl(.05, 2.0), M['steel'], (x, 0, 1.24)); bpy.ops.mesh.primitive_torus_add(major_radius=.13, minor_radius=.035, location=(x, 0, .12), rotation=(math.pi / 2, 0, 0)); b = bpy.context.object; b.data.materials.append(M['steel'])
        for q in (a, b): q.parent = r
        rods.append(r); n = obj('needle', cyl(.05, 2.1), M['brass'], (x, .75, 2.95), rot=(math.pi / 2, 0, 0)); tip = obj('tip', cyl(.075, .10), red, (x, 1.80, 2.95), rot=(math.pi / 2, 0, 0)); needles.append((n, tip))
        k = bpy.data.objects.new('k', None); sc.collection.objects.link(k); k.location = (x, -.45, 2.35)
        for bx, lo in ((box(.10, .10, .72), (0, 0, .33)), (box(.10, .58, .10), (0, .27, 0))): q = obj('ck', bx, M['dark'], lo, bevel=.02); q.parent = k
        cranks.append(k)
    def card_mesh(hole):
        bm = bmesh.new(); S_ = [-3.1] + [v for x in X for v in ((x - .16, x + .16) if hole == X.index(x) else ())] + [3.1]
        for a, b in zip(S_[::2], S_[1::2]): bmesh.ops.create_cube(bm, size=1, matrix=mathutils.Matrix.Translation(((a + b) / 2, 0, 0)) @ mathutils.Matrix.Diagonal((b - a, .07, 1.5, 1)))
        if hole is not None: 
            for z in (.455, -.455): bmesh.ops.create_cube(bm, size=1, matrix=mathutils.Matrix.Translation((X[hole], 0, z)) @ mathutils.Matrix.Diagonal((.33, .07, .59, 1)))
        return bm
    solid, holed = obj('solid', card_mesh(None), cardm), obj('holed', card_mesh(2), cardm); plug = obj('plug', box(.30, .06, .30), red)
    sh = obj('shuttle', box(1.1, .26, .22), wood, bevel=.09); weft = tube('weft', .085, hot, 40); old = [tube('old%d' % i, .085, hot, 40) for i in range(2)]; C = cam((5, -9, 5), (0, 0, 1.2), 40); WY = -1.55; WZ = .30
    H = .92; push_of = lambda k: .55 * k      # card travel; crank turns with it, rod climbs by the arm
    def lift(k): return H * math.sin(k * 1.05) / math.sin(1.05)
    for f in range(A.start, A.end, A.step):
        t = f / 30; g = lambda a, d=.6: sm((t - a) / d); inT, inR, inN = g(.1, 1.2), g(3.9, 1.0), g(9.4, 1.0)
        # one thread up (his hand), then the solid card, then the card with a hole
        one = g(12.9, .8) * (1 - g(19.4, .8)); c1 = g(22.6, 1.0) * (1 - g(34.9, .9)); c2 = g(45.6, 1.0); K = [max(one if i == 2 else 0, c1, c2 if i != 2 else 0) for i in range(N)]
        for i, x in enumerate(X):
            h = lift(K[i]); ln = inT; path(warp[i], [(x, -3.5 + 7.1 * j / 14 * ln, .0 + h * max(0, 1 - abs(-3.5 + 7.1 * j / 14) / 3.5)) for j in range(15)]); rods[i].location = (0, 0, h + (1 - inR) * 6); d = push_of(K[i]); hole = c2 if i == 2 else 0
            for q in needles[i]: q.location.y = (.75 if q is needles[i][0] else 1.80) - d + (1 - inN) * 7
            cranks[i].rotation_euler = (K[i] * 1.05, 0, 0); cranks[i].location.z = 2.35 + (1 - inN) * 6; cranks[i].scale = (1, 1, 1)
        rail.location.z = 2.35 + (1 - inN) * 6; ci = g(20.4, 1.0); cy1 = 1.90 - push_of(c1) + (1 - ci) * 0 ; solid.location = (0 - (1 - ci) * 8 - g(40.0, .9) * 16, cy1 + .04, 2.95); solid.hide_render = ci <= 0; hin = g(40.3, .9); cut = g(42.6, .35); holed.location = (0 + (1 - hin) * 9, 1.94 - push_of(c2), 2.95); holed.hide_render = hin <= 0; plug.location = (X[2] + (1 - hin) * 9, 1.94 - .5 * cut, 2.95 - 2.6 * cut * cut); plug.rotation_euler = (3 * cut, 0, 0); plug.hide_render = hin <= 0 or cut >= 1
        # the shuttle: pass 1 under one, pass 2 under all, pass 3 under four and over one
        ps = [(15.4, 1.3, WY - .0), (30.6, 1.3, WY - .0), (52.2, 1.5, WY - .0)]; act = [p for p in ps if t >= p[0]]; vis = bool(act)
        for q in (sh, weft): q.hide_render = not vis
        for j, o in enumerate(old): o.hide_render = True
        if vis:
            a, d, wy = act[-1]; k = sm((t - a) / d); xh = -4.4 + 8.8 * k; beat = sm((t - a - d - 2.4) / .5) if len(act) < 3 else 0; sh.location = (xh, wy, WZ); sh.hide_render = k >= 1; path(weft, [(-4.2 + (min(xh, 4.2) + 4.2) * j / 39, wy - 1.2 * beat, WZ - (.0)) for j in range(40)]); weft.hide_render = beat >= 1
        z = sm((t - 45) / 2.5) * (1 - sm((t - 50.5) / 1.5)); w = sm((t - 51) / 2) * (1 - sm((t - 60.5) / 1.5)); e = g(9.0, 2.0); look(C, (4.9 - 1.6 * w + .9 * z, -9.6 + .6 * w, 4.6 + 1.9 * w - .3 * z), (.15, .2 - .5 * w, .75 + .75 * e - .75 * w)); C.data.lens = 38 + 3 * w + 2 * z
        bpy.context.view_layer.update(); track[f] = dict(th=[P2(C, (x, WY, lift(K[i]) * (1 - abs(WY) / 3.5))) for i, x in enumerate(X)], rod=[P2(C, (x, 0, 1.7 + lift(K[i]))) for i, x in enumerate(X)], nd=[P2(C, (x, .6, 2.95)) for x in X], card=P2(C, (3.1, 1.9, 3.7)), hole=P2(C, (X[2], 1.9, 2.95)), weft=P2(C, (-3.4, WY, WZ)), end=P2(C, (3.6, WY, WZ)))
        rend(f, [round(v, 4) for v in K + [inT, inR, inN, ci, hin, cut, c1, c2, z, w, e]] + [round((t - act[-1][0]) if vis and t - act[-1][0] < 5 else 9, 3)])
    if A.json: json.dump(track, open(A.json, 'w'))
if A.scene == 'rods2':      # S138 S139: his own drawing. Iron = an upside down L, a knot at its end, a rope through a fixed red ring, a knot on the thread. The card pushes the iron to the right, the rope follows it through the ring, the thread climbs. 0 = 1636 s
    import re as _re
    T_ = _re.findall(r"'([.#]{20})'", open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'motion-library', 'src', 'ram', 'Weave.tsx'), encoding='utf8').read().split('const on')[0]); TREE = T_[:24]; TREE[9] = '....############....'; COL = (8, 9, 10, 11, 12)
    studio(); M = metals(); bpy.data.objects['wall'].location = (-9, 0, 0); bpy.data.objects['wall'].rotation_euler = (0, 0, math.pi / 2); world((.60, .62, .64), .46); area((7, -6, 7), (0, 0, 1), 4, 520, (1, .96, .9)); thr = mat('thr', '#F4F8F9', rough=.8); hot = mat('hot', '#E0872F', rough=.7); wood = mat('wood', '#8A5A34', rough=.55, bump=.25, scale=5, mix='#6B4325'); cardm = mat('cardm', '#F1F4F4', rough=.85); red = M['red']; rope = mat('rope', '#141414', rough=.8); iron = mat('iron', '#2E6E57', metal=.35, rough=.38); N = 5; X = [(i - 2) * .86 for i in range(N)]; track = {}; HOLE = 3
    ZA, ZR, E0, YA, TR = 3.25, 1.95, .24, -2.45, 1.30      # arm height, ring height, knot above the ring at rest, left end of the arm, travel of the card
    def tube(name, r, m, n):
        c = bpy.data.curves.new(name, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 5; s_ = c.splines.new('POLY'); s_.points.add(n - 1); c.materials.append(m); c.use_fill_caps = True; o = bpy.data.objects.new(name, c); sc.collection.objects.link(o); return o
    def path(o, P):
        for q, p in zip(o.data.splines[0].points, P): q.co = (*p, 1)
    def ball(r, m): bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=28, v_segments=16, radius=r); return obj('knot', bm, m, smooth=True)
    warp = [tube('w%d' % i, .062, thr, 41) for i in range(N)]; irons = [tube('l%d' % i, .085, iron, 14) for i in range(N)]; ropes = [tube('r%d' % i, .034, rope, 22) for i in range(N)]; k1 = [ball(.13, rope) for _ in X]; k2 = [ball(.12, rope) for _ in X]
    beam1, beam2 = obj('b1', box(5.0, .34, .34), wood, (0, -3.5, -.05), bevel=.05), obj('b2', box(5.0, .34, .34), wood, (0, 3.6, -.05), bevel=.05); rail = obj('rail', box(5.0, .10, .10), red, (0, -.62, ZR), bevel=.02); rings = []
    for x in X:
        bpy.ops.mesh.primitive_torus_add(major_radius=.19, minor_radius=.045, major_segments=48, minor_segments=14, location=(x, 0, ZR)); q = bpy.context.object; q.data.materials.append(red); [setattr(f_, 'use_smooth', True) for f_ in q.data.polygons]; h_ = obj('hold', box(.07, .40, .07), red, (x, -.40, ZR), bevel=.015); rings += [q, h_]
    def card_mesh(holes):      # a card standing across the arms, one square hole per free rod
        bm = bmesh.new(); xs = [-2.35] + [v for i in sorted(holes) for v in (X[i] - .19, X[i] + .19)] + [2.35]
        for a, b in zip(xs[::2], xs[1::2]): bmesh.ops.create_cube(bm, size=1, matrix=mathutils.Matrix.Translation(((a + b) / 2, 0, 0)) @ mathutils.Matrix.Diagonal((b - a, .06, 1.36, 1)))
        for i in holes:
            for z in (.435, -.435): bmesh.ops.create_cube(bm, size=1, matrix=mathutils.Matrix.Translation((X[i], 0, z)) @ mathutils.Matrix.Diagonal((.382, .06, .49, 1)))
        return bm
    solid, holed = obj('solid', card_mesh([]), cardm), obj('holed', card_mesh([HOLE]), cardm); plug = obj('plug', box(.36, .05, .36), red); TR_ = TREE[2:23]; NC = len(TR_); strip = [obj('c%d' % r, card_mesh([i for i, c in enumerate(COL) if TR_[r][c] == '#']), cardm) for r in range(NC)]; lace = [tube('lace%d' % i, .022, rope, 24) for i in (0, 1)]
    sh = obj('shuttle', box(.26, 1.0, .22), wood, bevel=.09); sh.rotation_euler = (0, 0, math.pi / 2); weft = tube('weft', .075, hot, 40); C = cam((8, -5, 5), (0, 0, 1.4), 40); WY, WZ = 1.5, .26; CY = YA - .13
    lift = lambda k: math.hypot(TR * k, E0) - E0      # the rope keeps its length: what the iron takes above the ring, the thread gives below it
    ROW = [(60.75 + .5 * r, .5) if r < 3 else (62.25 + (r - 3) * .16667, .16667) for r in range(NC)]      # three cards on his three words, then the strip runs
    for f in range(A.start, A.end, A.step):
        t = f / 30; g = lambda a, d=.6: sm((t - a) / d); inT, inR, inN = g(.1, 1.2), g(3.0, 1.0), g(9.2, 1.0); run = t >= 59.7
        one = g(12.9, .8) * (1 - g(19.4, .8)); c1 = g(22.6, 1.0) * (1 - g(34.9, .9)); c2 = g(45.6, 1.0) * (1 - g(59.0, .6)); K = [max(one if i == 2 else 0, c1, c2 if i != HOLE else 0) for i in range(N)]; pz = 0; cur = -1; sy = 0
        if run:
            cur = 0
            for r, (a, d) in enumerate(ROW):
                if t >= a: cur = r
            a, d = ROW[cur]; u = (t - a) / d; p = 0 if t < ROW[0][0] else 1 if cur == NC - 1 and u > .4 else sm(u / .42) * (1 - sm((u - .8) / .2)); sy = p; nxt = sm((u - .82) / .18) if cur < NC - 1 and t >= ROW[0][0] else 0; pz = cur + nxt - (1 - g(59.7, .9)) * 4.2; K = [0 if TR_[cur][c] == '#' else p for c in COL]
        for i, x in enumerate(X):
            h = lift(K[i]); d = TR * K[i]; path(warp[i], [(x, y, h * max(0, 1 - (abs(y) / 3.3) ** 1.25) if abs(y) < 3.3 else 0) for y in [-3.5 + 7.1 * j / 40 * inT for j in range(41)]]); up = (1 - inR) * 6; dz = d
            L_ = YA + (1 - inN) * (-YA - .12); path(irons[i], [(x, L_ + d + (-.12 - L_) * j / 5, ZA + up) for j in range(6)] + [(x, d - .12 + .12 * math.sin(math.pi / 2 * j / 3), ZA - .12 + .12 * math.cos(math.pi / 2 * j / 3) + up) for j in range(1, 4)] + [(x, d, ZA - .12 - (ZA - .12 - ZR - E0) * j / 5 + up) for j in range(1, 6)]); irons[i].hide_render = inR <= 0
            E_, R_, Kz = (x, d, ZR + E0), (x, 0, ZR), h; path(ropes[i], [(x, d + (0 - d) * j / 8, ZR + E0 + (-E0) * j / 8 + up) for j in range(9)] + [(x, 0, ZR + (Kz - ZR) * j / 13 + up * (1 - j / 13)) for j in range(1, 14)]); k1[i].location = (x, d, ZR + E0 + up); k2[i].location = (x, 0, Kz); [setattr(q, 'hide_render', inR <= 0) for q in (ropes[i], k1[i], k2[i])]
        for q in rings + [rail]: q.location.z = ZR + (1 - inR) * 6; q.hide_render = inR <= 0
        ci = g(20.4, 1.0); hin = g(40.3, .9); cut = g(42.6, .35); out2 = g(59.0, .7); solid.location = ((1 - ci) * 7 + g(39.4, .9) * -14, CY + (TR + .06) * c1, ZA); solid.hide_render = ci <= 0 or t > 40.6; holed.location = ((1 - hin) * 7 - 14 * out2, CY + (TR + .06) * c2, ZA); holed.hide_render = hin <= 0 or out2 >= 1; plug.location = (X[HOLE] + (1 - hin) * 7, CY - .5 * cut, ZA - 2.8 * cut * cut); plug.rotation_euler = (3 * cut, 0, 0); plug.hide_render = hin <= 0 or cut >= 1
        def way(u_):      # the strip hangs from above, passes the arms, then folds away from the threads (u_ > 0 = still above)
            if u_ >= -1.0: return CY - .02 + (TR + .06) * sy * max(0, 1 - abs(u_) / 2.6), ZA + u_, 0
            v_ = -u_ - 1.0; return CY - .02 - .93 * v_, ZA - 1.0 - .36 * v_, -math.atan2(.93, .36)
        for r, q in enumerate(strip): y_, z_, r_ = way((r - pz) * 1.46); q.location = (0, y_, z_); q.rotation_euler = (r_, 0, 0); q.hide_render = not run or not -4.6 < (r - pz) * 1.46 < 5
        LP = []
        for r, q in enumerate(strip):
            if not q.hide_render: LP += [(q.location.y - .05 * math.cos(q.rotation_euler.x) - z_ * math.sin(q.rotation_euler.x) , q.location.z - .05 * math.sin(q.rotation_euler.x) + z_ * math.cos(q.rotation_euler.x)) for z_ in (-.66, .66)]
        for i, q in enumerate(lace): q.hide_render = not LP; LQ = (LP + [LP[-1]] * 24)[:24] if LP else []; LP and path(q, [((-1, 1)[i] * 2.1, y_, z_) for y_, z_ in LQ])
        act = [p for p in ((15.4, 1.3), (30.6, 1.3), (52.2, 1.5)) if t >= p[0]]; vis = bool(act) and not run
        for q in (sh, weft): q.hide_render = not vis
        if vis:
            a, d = act[-1]; k = sm((t - a) / d); xh = 3.4 - 6.8 * k; gone = sm((t - a - d - 2.6) / .5) if len(act) < 3 else sm((t - 59.0) / .5); sh.location = (xh, WY, WZ); sh.hide_render = k >= 1; path(weft, [(3.2 + (max(xh, -3.2) - 3.2) * j / 39, WY + 1.4 * gone, WZ if len(act) < 3 else WZ) for j in range(40)]); weft.hide_render = gone >= 1
        z = sm((t - 45) / 2.0) * (1 - sm((t - 50.5) / 1.5)); w = sm((t - 51) / 2) * (1 - sm((t - 58.6) / 1.2)); e = g(8.6, 1.6); q_ = g(59.6, 1.2); look(C, (10.0 - 1.6 * z - 1.6 * w, -6.6 - .6 * z + 4.6 * w - .4 * q_, 5.7 + .1 * z + 2.6 * w + .5 * q_), (0, -.05 - 1.0 * z + 1.35 * w + 1.1 * q_, .75 + .75 * e + .4 * z - 1.0 * w + .25 * q_)); C.data.lens = 40 + 7 * z + 3 * w - 3 * q_
        bpy.context.view_layer.update(); track[f] = dict(th=[P2(C, (x, WY, lift(K[i]) * max(0, 1 - (WY / 3.3) ** 1.25))) for i, x in enumerate(X)], rod=[P2(C, (x, TR * K[i], 2.7)) for i, x in enumerate(X)], arm=[P2(C, (x, -1.4 + TR * K[i], ZA)) for i, x in enumerate(X)], ring=[P2(C, (x, 0, ZR)) for x in X], knot=[P2(C, (x, 0, lift(K[i]))) for i, x in enumerate(X)], card=P2(C, (2.3, CY, ZA + .6)), hole=P2(C, (X[HOLE], CY + (TR + .06) * c2, ZA)), weft=P2(C, (X[HOLE], WY, WZ)))
        rend(f, [round(v, 4) for v in K + [inT, inR, inN, ci, hin, cut, c1, c2, z, w, e, q_, pz, sy, out2, g(39.4, .9)]] + [round((t - act[-1][0]) if vis and t - act[-1][0] < 5 else 9, 3), run, vis])
    if A.json: json.dump(track, open(A.json, 'w'))
if A.scene in ('hills', 'sheep'):      # the shepherd's land and one walking sheep (24 frame loop, walks to the left)
    random.seed(9); sun = bpy.data.lights.new('sun', 'SUN'); sun.energy = 4.2; sun.angle = .02; sun.color = (1, .90, .74); so = bpy.data.objects.new('sun', sun); so.rotation_euler = (math.radians(52), 0, math.radians(-38)); sc.collection.objects.link(so); world((.42, .60, .86), .75)
    if A.scene == 'hills':
        def terrain(sx, sy, n, amp, base, m, seed, scl):
            bm = bmesh.new(); V = [[bm.verts.new(((i / n - .5) * sx, j / n * sy, base + amp * noise.noise(Vector((i / n * scl + seed, j / n * scl, seed))) + .12 * amp * noise.noise(Vector((i / n * scl * 6, j / n * scl * 6, seed))))) for i in range(n + 1)] for j in range(n + 1)]
            for j in range(n):
                for i in range(n): bm.faces.new((V[j][i], V[j][i + 1], V[j + 1][i + 1], V[j + 1][i]))
            return obj('land', bm, m, smooth=True)
        grass = mat('grass', '#B9A05A', rough=1, bump=.9, scale=14, mix='#7E7A3A'); far = mat('far', '#A79A6A', rough=1, bump=.5, scale=5, mix='#7F8560'); hz = mat('hz', '#9FB0B4', rough=1)
        terrain(60, 34, 160, .55, -.25, grass, 1.3, 7).location.y = -4; a = terrain(120, 30, 120, 5.2, .2, far, 5.1, 5); a.location.y = 30; b = terrain(200, 30, 100, 9, 1.5, hz, 9.4, 5); b.location.y = 62
        ms = [mat('w%d' % i, c, rough=.95, bump=.6, scale=6, mix=d) for i, (c, d) in enumerate((('#C2B79A', '#8E836A'), ('#A89C80', '#75694F'), ('#D3CAB2', '#9C9178')))]; k = 0
        def wall(P):
            global k
            for (x0, y0), (x1, y1) in zip(P, P[1:]):
                L_ = math.hypot(x1 - x0, y1 - y0); n = int(L_ / .52)
                for r in range(3):
                    for i in range(n): t = (i + .5 * (r % 2)) / n; k += 1; s = stone(.30 - .03 * r, k * .7, ms[k % 3], (x0 + (x1 - x0) * t + random.uniform(-.06, .06), y0 + (y1 - y0) * t, -.05 + r * .34 + random.uniform(-.04, .04)), .72); s.scale.x = random.uniform(.95, 1.25)
        wall([(-9, 8.5), (-2.6, 10.2)]); wall([(.6, 10.6), (10, 9.0)]); wall([(-9, 8.5), (-13, 2)]); wall([(10, 9.0), (14, 2)])
        for i in range(260): r = random.uniform(.05, .14); x, y = random.uniform(-14, 14), random.uniform(-1, 20); stone(r, i, ms[i % 3], (x, y, -.12), .7)
        tuft = mat('tuft', '#8E8A3E', rough=1)
        for i in range(520):
            x, y = random.uniform(-15, 15), random.uniform(-2, 24); o = obj('t', cyl(.05, .34, 5, 0), tuft, (x, y, .02), (random.uniform(-.4, .4), random.uniform(-.4, .4), 0)); o.scale = (1, 1, random.uniform(.5, 1.5))
        sc.view_settings.look = 'AgX - Medium High Contrast' if 'AgX - Medium High Contrast' in [l.identifier for l in sc.view_settings.bl_rna.properties['look'].enum_items] else 'None'
        cam((0, -7.2, 1.95), (0, 10, 1.55), 34, 9, 5.6); render(0)
    else:
        sc.render.film_transparent = True; wool = mat('wool', '#EFE9DC', rough=1, bump=1.0, scale=9, mix='#CFC5B2'); dk = mat('dk', '#3A2C24', rough=.8); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=6, radius=1)
        for v in bm.verts:
            d = v.co.normalized(); c = noise.cell_vector(d * 5.2); bump = .10 * abs(noise.noise(d * 7)) + .07 * noise.noise(d * 15); v.co = Vector((d.x * 1.02, d.y * .60, d.z * .66)) * (1 + bump)
        body = obj('body', bm, wool, (0, 0, 1.28), smooth=True); hd = bpy.data.objects.new('hd', None); sc.collection.objects.link(hd); hd.location = (-1.0, 0, 1.62)
        def ball(s, m, loc, rot=(0, 0, 0)): bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=20, radius=1); bmesh.ops.scale(bm, vec=s, verts=bm.verts); return obj('b', bm, m, loc, rot, smooth=True)
        eye = mat('eye', '#0A0A0A', rough=.1); wh = mat('wh', '#F6F2E8', rough=.5)
        for q in (ball((.30, .19, .21), dk, (-.16, 0, -.06), (0, -.5, 0)), ball((.25, .24, .22), wool, (.06, 0, .12)), ball((.05, .17, .08), dk, (.02, -.25, .02), (.5, 0, .3)), ball((.05, .17, .08), dk, (.02, .25, .02), (-.5, 0, -.3)), ball((.035, .02, .035), wh, (-.20, -.17, .03)), ball((.022, .015, .022), eye, (-.215, -.187, .03))): q.parent = hd
        ball((.18, .12, .10), wool, (1.04, 0, 1.36)); legs = []
        for x, y, ph in ((-.52, -.26, 0), (-.46, .26, .5), (.50, -.26, .5), (.56, .26, 0)):
            p = bpy.data.objects.new('lg', None); sc.collection.objects.link(p); p.location = (x, y, .98); u = obj('u', cyl(.095, .62, 20, .075), dk, (0, 0, -.28), bevel=.02); l = bpy.data.objects.new('kn', None); sc.collection.objects.link(l); l.parent = p; l.location = (0, 0, -.52); w = obj('w', cyl(.07, .48, 20, .06), dk, (0, 0, -.20), bevel=.02); h = obj('h', box(.17, .14, .09), dk, (-.02, 0, -.44), bevel=.03); u.parent = p; w.parent = l; h.parent = l; legs.append((p, l, ph))
        cam((-1.2, -9, 1.9), (0, 0, 1.12), 62); world((.70, .74, .80), .85)
        for f in range(24):
            a = f / 24
            for p, l, ph in legs: q = 2 * math.pi * (a + ph); p.rotation_euler = (0, .42 * math.sin(q), 0); l.rotation_euler = (0, -.55 * max(0, math.cos(q)), 0)
            body.location.z = 1.28 + .025 * math.cos(4 * math.pi * a); hd.rotation_euler = (0, .10 * math.sin(4 * math.pi * a + 1), 0); hd.location.z = 1.62 + .03 * math.cos(4 * math.pi * a + .6); render(f)
if A.scene == 'desk2':      # S16: the separator, same desk and camera, the red printed wall of the outro behind it. --tex = folder with back.png + tent.png + the paper pictures
    code = _src[_src.index("world((.035, .055, .065), .5); T = A.tex"):]; code = '\n'.join(l[4:] if l.startswith('    ') else l for l in ('    ' + code).split('\n'))
    def backdrop(img):
        bm = bmesh.new(); uv = bm.loops.layers.uv.new(); vs = [bm.verts.new((x * 13, 0, 5.4 + z * 7.31)) for x, z in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; fc = bm.faces.new(vs)
        for l, q in zip(fc.loops, ((0, 0), (1, 0), (1, 1), (0, 1))): l[uv].uv = q
        m = mat('back', '#000000', rough=1); nt = m.node_tree; p = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(img); nt.links.new(t.outputs['Color'], p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = 1.15; p.inputs['Specular IOR Level'].default_value = 0; return obj('back', bm, m, (0, 12, 0))
    a = code.index("obj('wallb', box("); b = code.index("(0, 12, 6))", a) + len("(0, 12, 6))"); code = code[:a] + "backdrop(T + 'back.png')" + code[b:]
    code = code.replace("420, (.22, .62, .74))", "160, (1, .52, .36))").replace("150, (.45, .8, 1))", "210, (1, .80, .66))").replace("2.2, 90, (1, .86, .7))", "2.6, 420, (1, .88, .74))").replace("world((.035, .055, .065), .5)", "world((.10, .045, .035), .6)").replace("mat('bk%d' % i, c, rough", "mat('bk%d' % i, ('#2B1613', '#8E2A18', '#D2B596')[i], rough")
    exec(code)
