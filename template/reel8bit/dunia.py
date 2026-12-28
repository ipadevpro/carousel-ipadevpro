"""Dunia 3D reel 8-bit (Blender bpy): bahan, bentuk, maskot, tangan, cahaya, kamera, perender.
Dipakai adegan.py tiap episode:  from dunia import *  ...  jalan(pose, namaadegan)
Panggilan: python adegan.py <folder keluaran> <skala> <sampel> <pecahan/n | detik,detik>"""
import bpy, sys, math, random, os
from mathutils import Vector, Matrix
HERE = os.path.dirname(os.path.abspath(__file__)); FPS3, DUR = 15, 28
out = os.path.abspath(sys.argv[1]); SC = float(sys.argv[2]); SPP = int(sys.argv[3])
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; col = S.collection

def mat(name, rgb, rough=.5, sss=0, coat=0, trans=0, alpha=1, bump=0, scale=20, var=None, emit=0):
    m = bpy.data.materials.new(name); m.use_nodes = True; N = m.node_tree; b = next(n for n in N.nodes if n.type == 'BSDF_PRINCIPLED')
    I = b.inputs; I['Base Color'].default_value = (*rgb, 1); I['Roughness'].default_value = rough; I['Subsurface Weight'].default_value = sss
    I['Subsurface Radius'].default_value = (1, .3, .15); I['Subsurface Scale'].default_value = .08; I['Coat Weight'].default_value = coat; I['Coat Roughness'].default_value = .15
    I['Transmission Weight'].default_value = trans; I['Alpha'].default_value = alpha
    if emit: I['Emission Color'].default_value = (*rgb, 1); I['Emission Strength'].default_value = emit
    if var or bump:
        tc = N.nodes.new('ShaderNodeTexCoord'); n = N.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = 6
        N.links.new(tc.outputs['Object'], n.inputs['Vector'])
        if var:
            r = N.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = (*rgb, 1); r.color_ramp.elements[1].color = (*var, 1); r.color_ramp.elements[0].position = .35; r.color_ramp.elements[1].position = .65
            N.links.new(n.outputs['Fac'], r.inputs['Fac']); N.links.new(r.outputs['Color'], I['Base Color'])
        if bump:
            p = N.nodes.new('ShaderNodeBump'); p.inputs['Strength'].default_value = bump; p.inputs['Distance'].default_value = .02
            n2 = N.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = scale * 5; n2.inputs['Detail'].default_value = 4; N.links.new(tc.outputs['Object'], n2.inputs['Vector'])
            N.links.new(n2.outputs['Fac'], p.inputs['Height']); N.links.new(p.outputs['Normal'], I['Normal'])
    return m
def mesh(name, v, f, m, smooth=True):
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); me.update(); me.materials.append(m)
    if smooth: me.shade_smooth()
    o = bpy.data.objects.new(name, me); col.objects.link(o); return o
def tube(name, pts, radii, m, par=None):
    c = bpy.data.curves.new(name, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = 1; c.bevel_resolution = 4; c.resolution_u = 6; c.use_fill_caps = True
    s = c.splines.new('NURBS'); s.points.add(len(pts) - 1); s.use_endpoint_u = True; s.order_u = 3
    for q, p, r in zip(s.points, pts, radii): q.co = (*p, 1); q.radius = r
    c.materials.append(m); o = bpy.data.objects.new(name, c); col.objects.link(o)
    if par: o.parent = par
    return o

# ---- tubuh MakeHuman (CC0) -> lengan bawah + tangan, sumbu lengan = +X, siku di 0
V, F, grp, J = [], [], '', {}
for l in open(os.path.join(HERE, 'makehuman_base.obj')):
    p = l.split()
    if not p: continue
    if p[0] == 'v': V.append(Vector(map(float, p[1:4])))
    elif p[0] == 'g': grp = p[1]
    elif p[0] == 'f':
        ix = [int(q.split('/')[0]) - 1 for q in p[1:]]
        if grp == 'body': F.append(ix)
        elif grp.startswith('joint-'): J.setdefault(grp, set()).update(ix)
jc = lambda n: sum((V[i] for i in J['joint-' + n]), Vector()) / len(J['joint-' + n])
side = 'l'; E, Wr, Fg = jc(side + '-elbow'), jc(side + '-hand'), jc(side + '-finger-3-4'); T1 = jc(side + '-finger-1-4'); P5 = jc(side + '-finger-5-1'); P2 = jc(side + '-finger-2-1')
X = (Wr - E).normalized(); Z = (P2 - Wr).cross(P5 - Wr).normalized(); Z = (Z - X * Z.dot(X)).normalized()
Y = Z.cross(X); R = Matrix((X, Y, Z)); L = (Wr - E).length; k = 2.6 / L
sel = [f for f in F if all((V[i] - E).dot(X) > -L * .02 and (V[i] - E - X * (V[i] - E).dot(X)).length < L * .75 for i in f)]
ids = sorted({i for f in sel for i in f}); mp = {i: n for n, i in enumerate(ids)}
AV = [(R @ (V[i] - E)) * k for i in ids]; AF = [[mp[i] for i in f] for f in sel]
if sum((R @ (V[i] - E)).z for i in J['joint-' + side + '-finger-3-4']) > 0: pass

K0 = k; rnd = random.Random(5); PIH = math.pi / 2
lerp = lambda a, b, k: a + (b - a) * k
def ease(t, a, b): k = min(1, max(0, (t - a) / (b - a))); return k * k * (3 - 2 * k)
def eo(t, a, b): k = min(1, max(0, (t - a) / (b - a))); return 1 - (1 - k)**3
def metal(name, rgb, rough): m = mat(name, rgb, rough); next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Metallic'].default_value = 1; return m
ALL = {}; G = None
def grup(g):
    """semua benda yang dibuat sesudah ini hanya tampil di adegan g ('floor' = selalu, kecuali tanpa_lantai)"""
    global G; G = g
def reg(o, g=None): ALL.setdefault(g or G, []).append(o); return o
def empty(): o = bpy.data.objects.new('e', None); col.objects.link(o); return reg(o)
def par(o, p): o.parent = p; return o
def sph(r, m, loc=(0, 0, 0), s=(1, 1, 1), p=None, seg=32):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=r, location=loc); o = bpy.context.object; o.scale = s; o.data.materials.append(m); o.data.shade_smooth(); o.parent = p; return reg(o)
def box(sz, m, loc=(0, 0, 0), rot=(0, 0, 0), p=None, bev=.02):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.scale = sz; bpy.ops.object.transform_apply(location=False, rotation=False); o.data.materials.append(m)
    if bev: b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = 3
    o.parent = p; return reg(o)
def cyl(r, h, m, loc=(0, 0, 0), rot=(0, 0, 0), p=None, r2=None, v=40):
    bpy.ops.mesh.primitive_cone_add(vertices=v, radius1=r, radius2=r if r2 is None else r2, depth=h, location=loc, rotation=rot); o = bpy.context.object; o.data.materials.append(m); o.data.shade_auto_smooth() if hasattr(o.data, 'shade_auto_smooth') else None; o.parent = p; return reg(o)
def lathe(prof, m, p=None, n=56):
    v = [(r * math.cos(6.28319 * i / n), r * math.sin(6.28319 * i / n), z) for r, z in prof for i in range(n)]
    f = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(prof) - 1) for i in range(n)]
    o = mesh('l', v, f, m); o.parent = p; return reg(o)
def at(o, x, y, z=None, s=None):
    o.location = (x, y, o.location.z if z is None else z)
    if s is not None: o.scale = (s, s, s * .84)
def bead(o, x, y, r, z=0): o.location = (x, y, z + r * .80); o.scale = (r, r, r * .84)
def mix(a, b, k): return tuple(lerp(x, y, k) for x, y in zip(a, b))
def ubin(c1=(.05, .30, .33), c2=(.018, .15, .21), nat=(.012, .035, .05)):
    """lantai papan catur; dua warna harus beda terang supaya terbaca di kisi 135x240"""
    grup('floor'); TS = 1.0; tm = [mat('ubin0', c1, .55), mat('ubin1', c2, .55)]; box((29, 21, .1), mat('nat', nat, .9), (1.5, 4.5, -.13), bev=0); proto = []
    for m in tm: proto.append(box((TS - .055, TS - .055, .14), m, (0, 0, -60), bev=.025).data)
    for i in range(-13, 16):
        for j in range(-6, 15):
            o = bpy.data.objects.new('u', proto[(i + j) % 2]); col.objects.link(o); o.location = (i + .5, j + .5, -.07); b = o.modifiers.new('b', 'BEVEL'); b.width = .025; b.segments = 3; reg(o)
def bahan(): return mat('bhitam', (.01, .01, .015), .15, coat=1)
def mascot(g, m, r=1.):
    """maskot bulat berwajah; m = bahan badan. Kembali: (induk, bola mata) -> kedip(mata, t)"""
    grup(g); BLACK = bahan(); e = empty(); b = sph(r, m, (0, 0, r * .86), (1.06, 1.06, .88), e, 64); ey = []
    def on(x, z): y = -math.sqrt(max(0, 1 - (x / 1.06)**2 - ((z) / .88)**2)) * 1.06; return Vector((x * r, y * r, (z + .86) * r))
    for q in (-1, 1):
        p = on(q * .33, .16); o = sph(.17 * r, BLACK, p, (.85, .45, 1.15), e); ey.append(o); h = sph(.055 * r, mat('kilau', (1, 1, 1), .3, emit=3), p + Vector((-.045 * r, -.085 * r, .075 * r)), p=e); ey.append(h)
        c = on(q * .56, -.08); sph(.10 * r, mat('pipi', (1, .10, .25), .6, emit=.5), c, (1, .35, .6), e)
    pts = [on(x, -.12 - .10 * (1 - (x / .2)**2)) + Vector((0, -.015 * r, 0)) for x in (-.2, -.12, 0, .12, .2)]; reg(tube('mulut', pts, [.055 * r] * 5, BLACK, e)); return e, ey
def kedip(ey, t, tiap=1.9): bl = 1 if (t % tiap) > .12 else .12; ey[0].scale.z = ey[2].scale.z = 1.15 * bl; ey[1].scale = ey[3].scale = (1 if bl == 1 else .01,) * 3
def tangan(g, m_tangan, m_lengan, hk=.95):
    """tangan + lengan MakeHuman; titik (0,0,0) induknya = ujung jari"""
    grup(g); HN = empty(); me = bpy.data.meshes.new('tangan'); me.from_pydata([tuple(v) for v in AV], [], AF); me.materials.append(m_lengan); me.materials.append(m_tangan)
    for p, f in zip(me.polygons, AF): p.material_index = 1 if sum(AV[i].x for i in f) / len(f) > 2.15 else 0
    ho = bpy.data.objects.new('tangan', me); col.objects.link(ho); reg(ho); s_ = ho.modifiers.new('s', 'SUBSURF'); s_.levels = s_.render_levels = 2; me.shade_smooth(); ho.parent = HN
    ho.matrix_local = Matrix.Diagonal((hk, hk, hk, 1)) @ Matrix.Translation(-((R @ (Fg - E)) * K0)); return HN
# ---- cahaya
def light(loc, tgt, e, size, c):
    l = bpy.data.lights.new('l', 'AREA'); l.energy = e; l.size = size; l.color = c; o = bpy.data.objects.new('l', l); o.location = loc; o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); col.objects.link(o); return o
KEY = light((-3.2, -1.5, 5.5), (0, 0, 0), 420, 1.0, (1, .80, .55)); RIM = light((4, 4, 4), (0, 0, .3), 330, 1.5, (.42, .62, 1)); FIL = light((1, -6, 3), (0, 0, .5), 110, 3, (.75, .7, 1))
PAN = []      # jendela palsu yang terpantul di raksa
pm = mat('pantul', (1, .93, .78), .5, emit=7)
for i in range(2):
    for j in range(2):
        bpy.ops.mesh.primitive_plane_add(size=1.15, location=(-3.4 + i * 1.0, -3.4 - i * .7, 4.2 + j * 1.3)); o = bpy.context.object; o.rotation_euler = (Vector((0, 0, .3)) - o.location).to_track_quat('Z', 'Y').to_euler(); o.data.materials.append(pm); o.visible_camera = False; o.visible_diffuse = False; PAN.append(o)
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; BGN = w.node_tree.nodes['Background']
_n = w.node_tree; _b = _n.nodes.new('ShaderNodeBackground'); _b.inputs[0].default_value = (.62, .72, .88, 1); _b.inputs[1].default_value = .85; _m = _n.nodes.new('ShaderNodeMixShader'); _p = _n.nodes.new('ShaderNodeLightPath')
_o = next(q for q in _n.nodes if q.type == 'OUTPUT_WORLD'); _t = _n.nodes.new('ShaderNodeTexCoord'); _x = _n.nodes.new('ShaderNodeSeparateXYZ'); _r = _n.nodes.new('ShaderNodeValToRGB'); _n.links.new(_t.outputs['Generated'], _x.inputs[0]); _n.links.new(_x.outputs[2], _r.inputs[0])
_e = _r.color_ramp.elements; _e[0].position = .02; _e[0].color = (.02, .03, .09, 1); _e[1].position = .97; _e[1].color = (1, 1, 1, 1); q_ = _e.new(.38); q_.color = (.10, .14, .28, 1); q_ = _e.new(.72); q_.color = (.42, .52, .72, 1)
_h = _n.nodes.new('ShaderNodeMix'); _h.data_type = 'RGBA'; _h.blend_type = 'MULTIPLY'; _h.inputs[0].default_value = 1; _h.inputs[7].default_value = (1, 1, 1, 1); _n.links.new(_r.outputs[0], _h.inputs[6]); _n.links.new(_h.outputs[2], _b.inputs[0]); _b.inputs[1].default_value = 1.1
_n.links.new(_p.outputs['Is Glossy Ray'], _m.inputs[0]); _n.links.new(BGN.outputs[0], _m.inputs[1]); _n.links.new(_b.outputs[0], _m.inputs[2]); _n.links.new(_m.outputs[0], _o.inputs[0])
cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); col.objects.link(co); S.camera = co; cam.sensor_fit = 'VERTICAL'; cam.sensor_height = 36; cam.lens = 38
S.render.engine = 'CYCLES'; S.cycles.device = 'CPU'; S.cycles.samples = SPP; S.cycles.use_denoising = True; S.cycles.max_bounces = 5; S.cycles.caustics_reflective = S.cycles.caustics_refractive = False
S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = .5; S.render.use_persistent_data = True; S.render.image_settings.color_mode = 'RGB'
def view(p, l, lens=38): co.location = p; co.rotation_euler = (Vector(l) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); cam.lens = lens
CUR = None; TANPA_LANTAI = set()
def show(g):
    global CUR
    if g == CUR: return
    CUR = g; fl = g not in TANPA_LANTAI
    for n, os_ in ALL.items():
        for o in os_: o.hide_render = not (n == g or (n == 'floor' and fl))
def mood(k, dark=0):
    BGN.inputs[0].default_value = (*mix((.07, .08, .16), (.10, .02, .22), k), 1); BGN.inputs[1].default_value = .8; _h.inputs[7].default_value = (*mix((1, 1, 1), (.9, .62, 1), k), 1)
    KEY.data.energy = 420 * (1 - .65 * k) * (1 - dark); KEY.data.color = mix((1, .80, .55), (.85, .35, 1), k); RIM.data.color = mix((.42, .62, 1), (.2, .9, 1), k)

def jalan(pose, nama, tanpa_lantai=()):
    """nama(t) -> nama grup adegan; pose(t, g) menggerakkan benda dan kamera"""
    TANPA_LANTAI.update(tanpa_lantai); a = sys.argv[4]; S.render.threads_mode = 'FIXED'; S.render.threads = 1 if '/' in a else 2; os.makedirs(out, exist_ok=True)
    ns = [n for n in range(FPS3 * DUR) if n % int(a.split('/')[1]) == int(a.split('/')[0])] if '/' in a else [int(float(x) * FPS3) for x in a.split(',')]
    S.render.resolution_x, S.render.resolution_y = int(360 * SC), int(640 * SC)
    for n in ns:
        f = os.path.join(out, f'{n:04d}.png')
        if '/' in a and os.path.exists(f): continue      # bisa dilanjutkan bila terputus
        t = n / FPS3 + .001; g = nama(t); show(g); mood(0); pose(t, g); S.render.filepath = f; bpy.ops.render.render(write_still=True)
