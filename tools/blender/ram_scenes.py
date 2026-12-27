# Ramadan 2027 series, episode 1 style tests (2026-12-27): stone + shelf sprites, the wheel that grows teeth, the miniature desk separator.
#   blender -b --factory-startup -P ram_scenes.py -- --scene stones|shelf|gear|desk --out <ABSOLUTE dir> [--start a --end b] [--res w h] [--samples n] [--tex dir] [--json file]
import bpy, bmesh, math, sys, os, argparse, random, json
from mathutils import Vector, noise
from bpy_extras.object_utils import world_to_camera_view as w2c
ap = argparse.ArgumentParser(); A_ = sys.argv[sys.argv.index('--') + 1:]
ap.add_argument('--scene', required=True); ap.add_argument('--out', required=True); ap.add_argument('--start', type=int, default=0); ap.add_argument('--end', type=int, default=1); ap.add_argument('--step', type=int, default=1)
ap.add_argument('--res', type=int, nargs=2, default=[1920, 1080]); ap.add_argument('--samples', type=int, default=32); ap.add_argument('--tex', default=''); ap.add_argument('--json', default='')
A = ap.parse_args(A_); os.makedirs(A.out, exist_ok=True); random.seed(5)
sc = bpy.context.scene
for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
sc.render.engine = 'BLENDER_EEVEE'; sc.render.resolution_x, sc.render.resolution_y = A.res; sc.render.fps = 30
sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'; sc.eevee.taa_render_samples = A.samples; sc.eevee.use_raytracing = True
sc.view_settings.view_transform = 'AgX'
W = bpy.data.worlds.new('W'); sc.world = W; BG = next(n for n in W.node_tree.nodes if n.type == 'BACKGROUND')
def world(c, s): BG.inputs['Color'].default_value = (*c, 1); BG.inputs['Strength'].default_value = s
lin = lambda h: tuple((int(h[i:i + 2], 16) / 255) ** 2.2 for i in (1, 3, 5))
sm = lambda x: 0 if x <= 0 else 1 if x >= 1 else x * x * (3 - 2 * x)
ea = lambda f, a, b: sm((f - a) / (b - a))
def back(x, s=1.4):
    if x <= 0: return 0
    if x >= 1: return 1
    x -= 1; return x * x * ((s + 1) * x + s) + 1
def mat(name, col, metal=0., rough=.5, coat=0., bump=0., scale=6., mix=None, img=None, emit=0.):
    m = bpy.data.materials.new(name); nt = m.node_tree; p = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); L = nt.links
    p.inputs['Base Color'].default_value = (*lin(col), 1); p.inputs['Metallic'].default_value = metal; p.inputs['Roughness'].default_value = rough; p.inputs['Coat Weight'].default_value = coat
    if emit: p.inputs['Emission Color'].default_value = (*lin(col), 1); p.inputs['Emission Strength'].default_value = emit
    if img:
        t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(img); L.new(t.outputs['Color'], p.inputs['Base Color'])
    if bump or mix:
        tc = nt.nodes.new('ShaderNodeTexCoord'); n1 = nt.nodes.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = scale; n1.inputs['Detail'].default_value = 9; n1.inputs['Roughness'].default_value = .62; L.new(tc.outputs['Object'], n1.inputs['Vector'])
        if mix and not img:
            r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .36; r.color_ramp.elements[1].position = .66
            r.color_ramp.elements[0].color = (*lin(mix), 1); r.color_ramp.elements[1].color = (*lin(col), 1); L.new(n1.outputs[0], r.inputs[0]); L.new(r.outputs[0], p.inputs['Base Color'])
        if bump:
            b = nt.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value = bump; b.inputs['Distance'].default_value = .03; L.new(n1.outputs[0], b.inputs['Height']); L.new(b.outputs[0], p.inputs['Normal'])
    return m
def obj(name, bm, m, loc=(0, 0, 0), rot=(0, 0, 0), smooth=False, bevel=0.):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); me.materials.append(m); o.location = loc; o.rotation_euler = rot; sc.collection.objects.link(o)
    if smooth:
        for q in me.polygons: q.use_smooth = True
    if bevel:
        b = o.modifiers.new('b', 'BEVEL'); b.width = bevel; b.segments = 3; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(35)
        o.modifiers.new('w', 'WEIGHTED_NORMAL')
        for q in me.polygons: q.use_smooth = True
    return o
def box(sx, sy, sz):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=(sx, sy, sz), verts=bm.verts); return bm
def cyl(r, d, seg=64, r2=None):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=d); return bm
def area(loc, target, size, power, col=(1, 1, 1), sy=None):
    d = bpy.data.lights.new('a', 'AREA'); d.energy = power; d.color = col; d.size = size
    if sy: d.shape = 'RECTANGLE'; d.size_y = sy
    o = bpy.data.objects.new('a', d); o.location = loc; o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(o); return o
def cam(loc, tgt, lens=70, dof=None, fstop=2.8):
    c = bpy.data.cameras.new('c'); c.lens = lens; o = bpy.data.objects.new('c', c); sc.collection.objects.link(o); sc.camera = o; look(o, loc, tgt)
    if dof is not None: c.dof.use_dof = True; c.dof.focus_distance = dof; c.dof.aperture_fstop = fstop
    return o
def look(o, loc, tgt): o.location = loc; o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
def text(s, size, m, loc, rot=(math.pi / 2, 0, 0), ext=.012, font=None):
    c = bpy.data.curves.new('t', 'FONT'); c.body = s; c.size = size; c.extrude = ext; c.bevel_depth = .004; c.align_x = 'CENTER'; c.align_y = 'CENTER'
    if font: c.font = bpy.data.fonts.load(font)
    c.materials.append(m); o = bpy.data.objects.new('t', c); o.location = loc; o.rotation_euler = rot; sc.collection.objects.link(o); return o
def stone(r, seed, m, loc=(0, 0, 0), flat=.78):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=5, radius=1)
    for v in bm.verts:
        d = v.co.normalized(); q = d * 1.1 + Vector((seed * 3.7, seed, -seed)); k = 1 + .26 * noise.noise(q) + .09 * noise.noise(q * 2.7) + .018 * noise.noise(q * 9)
        v.co = Vector((d.x * k * 1.12, d.y * k, d.z * k * flat)) * r
    return obj('stone', bm, m, loc, smooth=True)
def gear_mesh(R, Ro, teeth, depth, hole=0, tooth=.5):     # profile in XZ, axis Y; second list = same points with full teeth
    base, full = [], []
    for i in range(teeth):
        c = 2 * math.pi * i / teeth; pw = math.pi / teeth
        for k in range(8): a = c - pw + (pw * (1 - tooth)) * k / 8; base.append((R, a)); full.append((R, a))
        for a, r in ((c - pw * tooth, R), (c - pw * tooth * .62, Ro * .985), (c - pw * tooth * .5, Ro), (c, Ro * 1.004), (c + pw * tooth * .5, Ro), (c + pw * tooth * .62, Ro * .985), (c + pw * tooth, R)): base.append((R, a)); full.append((r, a))
        for k in range(1, 9): a = c + pw * tooth + (pw * (1 - tooth)) * k / 9; base.append((R, a)); full.append((R, a))
    n = len(base); bm = bmesh.new(); P = lambda r, a, y: (r * math.sin(a), y, r * math.cos(a)); f1 = [bm.verts.new(P(r, a, -depth / 2)) for r, a in base]; f2 = [bm.verts.new(P(r, a, depth / 2)) for r, a in base]
    bm.faces.new(f1[::-1]); bm.faces.new(f2)
    for i in range(n): bm.faces.new((f1[i], f1[(i + 1) % n], f2[(i + 1) % n], f2[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return bm, [P(r, a, -depth / 2) for r, a in full] + [P(r, a, depth / 2) for r, a in full]
def grown(name, args, m, loc=(0, 0, 0), bevel=.02):
    bm, tgt = gear_mesh(*args); o = obj(name, bm, m, loc, bevel=bevel); o.shape_key_add(name='Basis'); k = o.shape_key_add(name='teeth')
    for i, q in enumerate(tgt): k.data[i].co = q
    return o, k
def render(f, name=None): sc.render.filepath = os.path.join(A.out, name or '%04d.png' % f); bpy.ops.render.render(write_still=True)
FONT = 'C:/Windows/Fonts/ariblk.ttf'

if A.scene in ('stones', 'shelf'):
    sc.render.film_transparent = True; world((.75, .72, .68), .55)
    area((-3, -5, 6), (0, 0, 0), 4, 620, (1, .95, .87)); area((5, -3, 1.5), (0, 0, 0), 3, 90, (.8, .88, 1))
    if A.scene == 'stones':
        look_ = cam((0, -7, 1.7), (0, 0, 0), 85); S1 = mat('s1', '#C9B79A', rough=.88, bump=.55, scale=3.2, mix='#8A7760'); S2 = mat('s2', '#A9A296', rough=.9, bump=.6, scale=3.5, mix='#6E675E'); S3 = mat('s3', '#D8CBB6', rough=.85, bump=.5, scale=2.6, mix='#A8937A'); B = mat('b', '#B4543C', rough=.85, bump=.6, scale=2.2, mix='#7C3224')
        for i, (sd, m) in enumerate(((1.3, S1), (2.9, S2), (4.4, S3), (6.1, S1), (8.2, S2))):
            o = stone(1.0, sd, m); o.rotation_euler = (.1, .15 * i, .8 * i); render(0, 'small%d.png' % i); bpy.data.objects.remove(o)
        o = stone(1.05, 3.3, B, flat=.86); render(0, 'big.png')
    else:
        cam((0, -9, 2.2), (0, 0, 0), 85); wd = mat('w', '#8A5A36', rough=.6, bump=.25, scale=2.2, mix='#5C3820'); dk = mat('k', '#1B1512', metal=.8, rough=.4)
        obj('p', box(4.0, .9, .16), wd, bevel=.02)
        for x in (-1.45, 1.45): obj('b', box(.08, .75, .34), dk, (x, .02, -.24), bevel=.02)
        render(0, 'shelf.png')
elif A.scene == 'gear':
    world((.62, .60, .58), .32); g = mat('bg', '#CFCAC1', rough=.95)
    obj('wall', box(40, .1, 40), g, (0, 3.2, 0))
    area((-5, -6, 6), (0, 0, 0), 3.2, 900, (1, .95, .88)); area((7, -3, -1), (0, 0, 0), 2.4, 260, (.82, .9, 1)); area((0, 1.5, 8), (0, 3.2, 0), 6, 420, (1, .98, .95)); area((-8, -8, 2.5), (0, 0, 0), 4, 650, (1, .93, .84)); sweep = area((-7, -3.4, 2.4), (0, 0, 0), .8, 700, (1, 1, 1), sy=5)
    for x in (-3.4, 4.6): obj('flag', box(1.2, .05, 7), mat('blk', '#0C0B0A', rough=1), (x, -9.4, 0)).visible_camera = False
    brass = mat('brass', '#D6A04A', metal=1, rough=.2, bump=.02, scale=60); dark = mat('dark', '#2A2623', metal=.9, rough=.35); ink = mat('ink', '#0B0807', rough=.85); red = mat('red', '#C2301F', rough=.28, coat=.6)
    piv = bpy.data.objects.new('piv', None); sc.collection.objects.link(piv); G, key = grown('gear', (1.42, 1.80, 10, .34), brass, bevel=.018)
    parts = [G, obj('hub', cyl(.34, .62), dark, rot=(math.pi / 2, 0, 0), bevel=.02), obj('cap', cyl(.13, .74), brass, rot=(math.pi / 2, 0, 0), bevel=.02)]
    for r, w in ((.58, .02), (1.28, .014)):
        bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=w, major_segments=96, minor_segments=10, rotation=(math.pi / 2, 0, 0), location=(0, -.172, 0)); t = bpy.context.object; t.data.materials.append(dark); parts.append(t)
        for q in t.data.polygons: q.use_smooth = True
    ring = bmesh.new(); vs = [[ring.verts.new((r * math.sin(2 * math.pi * i / 128), y, r * math.cos(2 * math.pi * i / 128))) for i in range(128)] for r, y in ((.59, -.172), (1.27, -.172))]      # dark enamel ring: the ivory digits read on it from far
    for i in range(128): j = (i + 1) % 128; ring.faces.new((vs[0][i], vs[0][j], vs[1][j], vs[1][i]))
    bmesh.ops.recalc_face_normals(ring, faces=ring.faces); parts.append(obj('enamel', ring, mat('enamel', '#122029', rough=.55)))
    ivory = mat('ivory', '#FBF6EA', rough=.7, emit=.55); fr = area((1.5, -13, 2.5), (0, 0, 0), 9, 850, (1, .93, .82)); fr.data.diffuse_factor = 0
    for i in range(10):
        a = 2 * math.pi * i / 10; parts.append(text(str(i), .42, ivory, (.95 * math.sin(a), -.176, .95 * math.cos(a)), (math.pi / 2, a, 0), font=FONT))
    for p in parts: p.parent = piv
    bm = bmesh.new(); v = [bm.verts.new(q) for q in ((-.16, -.09, .34), (.16, -.09, .34), (0, -.09, 0), (-.16, .09, .34), (.16, .09, .34), (0, .09, 0))]
    for q in ((0, 1, 2), (5, 4, 3), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)): bm.faces.new([v[i] for i in q])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); ptr = obj('ptr', bm, red, (0, -.2, 1.92), bevel=.015)
    rod = obj('rod', box(.92, .2, .16), red, (0, 0, 0), bevel=.05); C = cam((0, -10.6, 0), (0, 0, 0), 47); track = {}
    T1, T2 = (171, 183), (198, 210)
    for f in range(A.start, A.end, A.step):
        key.value = back((f - 74) / 26); e = ea(f, 96, 170); look(C, (-4.6 * e, -10.6 + 1.7 * e, 2.0 * e), (0, 0, .16 + .1 * e)); C.data.lens = 47 - 5.5 * e
        turn = ea(f, *T1) + ea(f, *T2); piv.rotation_euler = (0, -turn * math.pi / 5, 0); sweep.location.x = -7 + 12 * ea(f, 40, 165); sweep.rotation_euler = (-Vector(sweep.location)).to_track_quat('-Z', 'Y').to_euler()
        rk = ea(f, 146, 160); push = max(ea(f, T1[0] - 5, T1[1] - 3) * (1 - ea(f, T1[1], T1[1] + 8)), ea(f, T2[0] - 5, T2[1] - 3) * (1 - ea(f, T2[1], T2[1] + 8)))
        rod.location = (-2.34 - (1 - rk) * 3.2, 0, -.50 + push * 1.0); rod.rotation_euler = (0, .1 - push * .25, 0); ptr.location.z = 1.92 + (1 - ea(f, 118, 132)) * 2.6
        bpy.context.view_layer.update(); P = lambda q: [round(c, 1) for c in ((lambda n: (n.x * A.res[0], (1 - n.y) * A.res[1]))(w2c(sc, C, Vector(q))))]
        track[f] = dict(c=P((0, -.17, 0)), r=P((1.42, -.17, 0)), tip=P((1.8 * math.sin(math.pi / 5 * 2), -.17, 1.8 * math.cos(math.pi / 5 * 2))), ptr=P((0, -.2, 2.26)), rod=P(tuple(rod.location)))
        if not A.json: render(f)
    if A.json: json.dump(track, open(A.json, 'w'))
elif A.scene == 'desk':
    world((.035, .055, .065), .5); T = A.tex.rstrip('/') + '/'
    wood = mat('wood', '#3A2A24', rough=.5, coat=.25, bump=.2, scale=2.5, mix='#1C1413'); obj('table', box(24, 16, .3), wood, (0, 3, -.15))
    def sheet(img, w, h, loc, rz, lift=.01):
        bm = bmesh.new(); uv = bm.loops.layers.uv.new(); vs = [bm.verts.new((x * w / 2, y * h / 2, lift + (.05 * abs(x) if x > 0 and y > 0 else 0))) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; fc = bm.faces.new(vs)
        for l, q in zip(fc.loops, ((0, 0), (1, 0), (1, 1), (0, 1))): l[uv].uv = q
        return obj('sheet', bm, mat('sh' + img, '#ffffff', rough=.8, img=T + img), loc, (0, 0, rz))
    sheet('diff.jpg', 2.5, 3.3, (-2.7, 1.1, 0), .25); sheet('loomcards.jpg', 2.4, 3.2, (3.3, 2.5, .0), -.3); sheet('plimpton322.jpg', 3.4, 2.36, (.4, 3.7, .0), .1); sheet('card.jpg', 2.6, 1.47, (2.35, .1, .02), .42)
    for i, (c, h, w, r) in enumerate((('#8E0F16', .34, 2.5, .1), ('#1F4450', .28, 2.3, -.12), ('#C9D3D5', .30, 2.1, .2))): z = .34 / 2 + sum((.34, .28, .30)[:i]) if i else .17; obj('book', box(w, 1.7, h), mat('bk%d' % i, c, rough=.65, bump=.15, scale=9), (-3.6, 4.3, z), (0, 0, r), bevel=.03); obj('pg', box(w - .06, 1.66, h * .74), mat('pg%d' % i, '#E9EEEE', rough=.9), (-3.55, 4.24, z), (0, 0, r))
    brass = mat('brass', '#C8923E', metal=1, rough=.28); dark = mat('dk', '#241F1C', metal=.8, rough=.4)
    g1, k1 = grown('g', (.72, .92, 10, .2), brass, (-.95, 1.9, .90), .012); k1.value = 1; g1.rotation_euler = (0, 0, .35); h1 = obj('h', cyl(.18, .34), dark, (-.95, 1.9, .90), (math.pi / 2, 0, .35), bevel=.01)
    S = [mat('s%d' % i, c, rough=.88, bump=.5, scale=5, mix=d) for i, (c, d) in enumerate((('#A9B0B1', '#69767A'), ('#8E979A', '#59666B'), ('#C3C9CA', '#8B979B')))]
    for i, (x, y, r) in enumerate(((-2.05, .1, .24), (-1.55, -.15, .2), (-1.8, .5, .22), (-1.2, .3, .18), (-2.4, .55, .19))): stone(r, i * 1.7 + 1, S[i % 3], (x, y, r * .7))
    tent = sheet('tent.png', 2.1, 1.37, (1.05, 1.6, .665), 0, 0); tent.rotation_euler = (math.radians(80), 0, -.12)
    glass = mat('gl', '#FFB765', rough=.1, emit=16); obj('bulb', cyl(.035, .3, 12), glass, (3.0, 4.6, 1.02)); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=40, v_segments=24, radius=.42); sh = mat('shell', '#FFF3DF', rough=.02); p = next(n for n in sh.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); p.inputs['Alpha'].default_value = .16; sh.surface_render_method = 'BLENDED'
    obj('shell', bm, sh, (3.0, 4.6, 1.02), smooth=True); obj('sock', cyl(.2, .5), brass, (3.0, 4.6, .4), bevel=.02); obj('base', cyl(.5, .16), dark, (3.0, 4.6, .08), bevel=.03)
    pl = bpy.data.lights.new('p', 'POINT'); pl.energy = 60; pl.color = (1, .62, .3); po = bpy.data.objects.new('p', pl); po.location = (3.0, 4.5, 1.05); sc.collection.objects.link(po)
    key = area((-6, -1.5, 4.2), (0, 1.8, .3), .7, 900, (1, .93, .84)); area((6, -3, 5), (0, 2, 0), 5, 150, (.45, .8, 1)); area((-1.5, -5, 3), (-.9, 1.9, .9), 2.2, 90, (1, .86, .7)); area((2, 9.5, 4), (0, 12, 1), 5, 420, (.22, .62, .74)); obj('wallb', box(40, .1, 16), mat('wb', '#395860', rough=.95, bump=.2, scale=1.4, mix='#203A42'), (0, 12, 6)); C = cam((0, -6, 2), (0, 2, .6), 55, 6, 1.6)
    for f in range(A.start, A.end, A.step):
        e = ea(f, 0, 78); x = -2.7 + 3.5 * e; loc = (x, -3.9 + .3 * e, .95 + .75 * e); look(C, loc, (-1.4 + 2.35 * e, 1.75, .62 + .05 * e)); a, b = Vector((-1.5, .3, .3)), Vector((1.0, 1.5, .73)); t = a.lerp(b, ea(f, 14, 52)); C.data.dof.focus_distance = (t - Vector(loc)).length
        for q in (g1, h1): pass
        g1.rotation_euler = (0, f * .035, .35); g1.rotation_mode = 'ZYX' if False else 'XYZ'; pl.energy = 60 * (1 if f > 30 else (.15 if f % 7 < 3 else .6)) if f > 18 else 0; bsd = next(n for n in glass.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); bsd.inputs['Emission Strength'].default_value = pl.energy / 60 * 16
        render(f)
