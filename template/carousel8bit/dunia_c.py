"""Alat 3D carousel 8-bit (Blender), memakai mesin reel template/reel8bit/dunia.py.
adegan.py tiap episode:  from dunia_c import *  ...  potret(pose)
gabung (bentuk organik menyatu), bayi, kuman, bedak, telon, sabun, awan, bintang, hati, dinding, ditambah semua alat dunia.py"""
import os, sys, json; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../reel8bit'))
from dunia import *
from mathutils import noise
from bpy_extras.object_utils import world_to_camera_view as wcv
def vcol(name, rough=.55, sss=.15):
    m = mat(name, (1, 1, 1), rough, sss); N = m.node_tree; b = next(n for n in N.nodes if n.type == 'BSDF_PRINCIPLED')
    a = N.nodes.new('ShaderNodeVertexColor'); a.layer_name = 'c'; N.links.new(a.outputs['Color'], b.inputs['Base Color']); return m
KULIT = vcol('kulit', .48, .30); HITAM = bahan(); PUTIH = mat('putih', (.86, .88, .92), .5); PINK = mat('pinkm', (.85, .10, .28), .4, coat=.4)
SK, RD = (.80, .40, .22), (.80, .035, .05)
def gabung(parts, vox, warna, p, halus=3):
    os_ = []
    for loc, s, *r in parts:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=40, ring_count=20, radius=1, location=loc, rotation=r[0] if r else (0, 0, 0)); o = bpy.context.object; o.scale = s; os_.append(o)
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in os_]; bpy.context.view_layer.objects.active = os_[0]; bpy.ops.object.join(); o = bpy.context.object
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    m = o.modifiers.new('r', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = vox; m = o.modifiers.new('s', 'SMOOTH'); m.iterations = halus; m.factor = .5
    bpy.ops.object.modifier_apply(modifier='r'); bpy.ops.object.modifier_apply(modifier='s'); me = o.data; me.materials.clear(); me.materials.append(KULIT); me.shade_smooth()
    c = me.color_attributes.new('c', 'FLOAT_COLOR', 'POINT')
    for v, k in zip(me.vertices, c.data): k.color = (*warna(v.co), 1)
    o.parent = p; return reg(o)
def bayi(g, ruam=1., baju=(.10, .42, .62), senang=False, angkat=0, tidur=False):
    """bayi duduk menghadap -Y, tinggi sekitar 3.2"""
    grup(g); e = empty(); K = Vector((0, -.02, 2.12 + angkat * .10))
    P = [(K, (1.02, .96, .92)), (K + Vector((-.50, -.42, -.34)), (.46, .44, .40)), (K + Vector((.50, -.42, -.34)), (.46, .44, .40)), (K + Vector((0, -.50, -.58)), (.42, .36, .26)),
         (K + Vector((-1.0, .05, -.10)), (.15, .20, .24)), (K + Vector((1.0, .05, -.10)), (.15, .20, .24)),
         ((0, -.14, 1.24 + angkat * .05), (.86, .80, .22)), ((0, -.08, .98), (.98, .82, .22)),
         ((0, 0, .42), (1.0, .84, .78))]
    for q in (-1, 1):
        P += [((q * .92, -.10, .74), (.32, .34, .32)), ((q * 1.08, -.30, .52), (.28, .34, .32), (0, q * .5, 0)), ((q * 1.14, -.62, .34), (.24, .34, .24)), ((q * 1.08, -.98, .28), (.21, .22, .19)),
              ((q * .74, -.80, -.02), (.42, .58, .37)), ((q * .92, -1.38, .0), (.33, .36, .32)), ((q * .96, -1.72, .16), (.25, .22, .36))]
    def warna(v):
        n = noise.noise(v * 5.) * .5 + noise.noise(v * 11.) * .3
        if v.y < 1 and abs(v.x) < .92 and v.z < .74 + .30 * max(0, abs(v.x) - .28) / .5 and v.z > -.05 and (abs(v.x) < .80 or v.z > .3 and abs(v.x) < .74) and v.y > -.95: return baju if int((v.z + 9) / .17) % 2 else tuple(min(1, x * 1.9 + .12) for x in baju)
        if v.z <= -.0 and abs(v.x) < .5 and v.y > -.85: return (.86, .88, .92)
        k = 0
        for z0, w_ in ((1.10, .10), (1.36, .13)): k = max(k, 1 - abs(v.z - z0 - .03 * math.sin(v.x * 6)) / w_)
        k = max(0, k) * (1 if v.y < .1 and abs(v.x) < .78 else 0) * ruam; k = min(1, max(0, k * 1.7 + n * 1.2 * (k > .05)))
        return mix(SK, RD, k)
    gabung(P, .035, warna, e, 3)
    def on(x, z, d=0):      # titik di wajah
        dx, dz = x / 1.02, z / .92; return K + Vector((x, -math.sqrt(max(0, 1 - dx * dx - dz * dz)) * .96 - d, z))
    for q in (-1, 1):
        p = on(q * .36, .10)
        if senang: reg(tube('mata', [p + Vector((q * -.15, -.03, -.03)), p + Vector((0, -.05, .13)), p + Vector((q * .15, -.02, -.03))], [.045] * 3, HITAM, e))
        else:
            sph(.17, HITAM, p, (.85, .45, 1.12), e); sph(.06, mat('kilau', (1, 1, 1), .3, emit=3), p + Vector((-.05, -.085, .08)), p=e)
        sph(.17, mat('pipi', (1, .12, .16), .6, emit=.25), K + Vector((q * .62, -.80, -.24)), (1, .30, .62), e)
        reg(tube('alis', [on(q * .22, .36 + (.0 if senang else .07), .02), on(q * .36, .42, .02), on(q * .50, .38 - (.0 if senang else .05), .02)], [.03] * 3, mat('alis', (.07, .03, .02), .8), e))
    sph(.09, mat('hidung', (.78, .30, .17), .5, .1), on(0, -.10, .02), (1.1, .8, .8), e)
    if senang: reg(tube('mulut', [on(-.24, -.27, .10), on(-.12, -.38, .10), on(0, -.42, .10), on(.12, -.38, .10), on(.24, -.27, .10)], [.045] * 5, HITAM, e))
    else: reg(tube('mulut', [on(-.13, -.42, .07), on(0, -.35, .08), on(.13, -.42, .07)], [.04] * 3, HITAM, e))
    R_ = mat('rambut', (.045, .02, .015), .6)
    sph(1, R_, K + Vector((0, .10, .10)), (1.03, .97, .90), e)       # topi rambut, ditutup wajah di depan
    for i, (x, h) in enumerate([(-.16, .30), (0, .42), (.16, .32)]): reg(tube('jambul', [K + Vector((x * .5, -.28, .86)), K + Vector((x, -.34, .98 + h * .5)), K + Vector((x * 2.0 + .05, -.42, .92 + h))], [.10, .08, .015], R_, e))
    return e
def bedak(p=None):
    e = empty(); e.parent = p; lathe([(0, 0), (.44, 0), (.50, .06), (.50, 1.05), (.44, 1.2), (.30, 1.30), (0, 1.30)], PUTIH, e); lathe([(.505, .28), (.52, .30), (.52, .92), (.505, .94)], PINK, e)
    lathe([(0, 1.62), (.30, 1.60), (.34, 1.54), (.34, 1.28), (.30, 1.27)], PINK, e)
    for i in range(6): sph(.045, HITAM, (.17 * math.cos(i * 1.047), .17 * math.sin(i * 1.047), 1.61), (1, 1, .5), e)
    return e
def telon(p=None):
    e = empty(); e.parent = p; lathe([(0, 0), (.36, 0), (.41, .06), (.41, .95), (.34, 1.12), (.17, 1.22), (.17, 1.36), (0, 1.36)], mat('minyak', (.85, .55, .03), .12, coat=1), e); lathe([(.415, .22), (.43, .24), (.43, .78), (.415, .80)], mat('label', (.90, .92, .88), .5), e)
    lathe([(0, 1.72), (.20, 1.70), (.23, 1.66), (.23, 1.32), (.20, 1.30)], mat('tutup', (.02, .42, .16), .35, coat=.5), e); return e
def sabun(p=None):
    e = empty(); e.parent = p; o = box((1.25, .75, .42), mat('sabun', (.90, .16, .06), .3, coat=.6), (0, 0, .50), (.55, 0, .12), e, .17)
    for i in range(12): sph(rnd.uniform(.07, .19), mat('busa', (.80, .92, 1), .1, coat=1), (rnd.uniform(-.75, .75), rnd.uniform(-.65, -.2), rnd.uniform(.05, .30)), p=e)
    return e
def kuman(m, p, r, loc, rot=0, jamur=False):
    e = empty(); e.parent = p; e.location = loc; e.rotation_euler = (0, rot, 0); e.scale = (r,) * 3
    if jamur:
        sph(.62, mat('tangkai', (.80, .74, .92), .5), (0, 0, -.45), (1.0, 1.15, 1.0), e); sph(1, m, (0, 0, .32), (1.12, .85, .62), e)
        for x, z in ((-.55, .55), (.1, .74), (.62, .52)): sph(.17, PUTIH, (x, -.85 * math.sqrt(max(0, 1 - (x / 1.12)**2 - ((z - .32) / .62)**2)) + .03, z), (1, .5, 1), e)
        y, zz = -.70, -.42
    else:
        sph(1, m, (0, 0, 0), (1, .95, .95), e); y, zz = -.93, .10
        for i in range(9): a = i * .698 + .2; tube('d', [(math.cos(a) * .85, 0, math.sin(a) * .85), (math.cos(a) * 1.28, 0, math.sin(a) * 1.28)], [.09, .13], m, e); reg(bpy.data.objects[-1]) if False else reg(col.objects[-1])
    s = .62 if jamur else 1
    for q in (-1, 1): sph(.21 * s, PUTIH, (q * .34 * s, y + .06, zz), (1, .6, 1.15), e); sph(.12 * s, HITAM, (q * .30 * s, y - .07, zz - .02), (1, .6, 1.1), e); reg(tube('al', [(q * .55 * s, y - .06, zz + .34 * s), (q * .15 * s, y - .10, zz + .20 * s)], [.05, .05], HITAM, e))
    reg(tube('ml', [(-.24 * s, y - .02, zz - .30 * s), (0, y - .06, zz - .42 * s), (.24 * s, y - .02, zz - .30 * s)], [.05] * 3, HITAM, e)); return e
def awan(x, y, z, s): [sph(r * s, mat('awan', (.9, .95, 1), .9, emit=.5), (x + a * s, y, z + b * s), (1, .5, .85)) for a, b, r in ((0, 0, .5), (.55, -.08, .38), (-.55, -.1, .36), (.2, .28, .36))]
def bintang(x, y, z, s, m):
    v = [(math.sin(i * math.pi / 5) * (s if i % 2 == 0 else s * .45), 0, math.cos(i * math.pi / 5) * (s if i % 2 == 0 else s * .45)) for i in range(10)]
    vv = [(a, -.08, c) for a, _, c in v] + [(a, .08, c) for a, _, c in v]; reg(mesh('b', [(x + a, y + b, z + c) for a, b, c in vv], [tuple(range(10)), tuple(range(19, 9, -1))] + [(i, i + 10, (i + 1) % 10 + 10, (i + 1) % 10) for i in range(10)], m, False))
def dinding(g, c, tekstur='papan', ukuran=4.2):
    """tekstur: papan, batu, keramik, kayu, granit, atau None (polos)"""
    grup(g); o = box((30, .1, 14), mat('dd' + g, c, .8), (0, 4.6, 6.9), bev=0); tekstur and foto(o, tekstur, ukuran, .85, 1.3); box((30, .16, .34), mat('ls' + g, tuple(min(1, x * 2.2 + .05) for x in c), .6), (0, 4.5, .17), bev=0)
def hati(x, z, s, m, y=-.5):
    pts = [(math.sin(a)**3, (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) / 16) for a in [i * 6.2832 / 40 for i in range(40)]]
    return reg(mesh('h', [(x + a * s, y, z + b * s) for a, b in pts] + [(x + a * s, y + .18, z + b * s) for a, b in pts], [tuple(range(40)), tuple(range(79, 39, -1))] + [(i, i + 40, (i + 1) % 40 + 40, (i + 1) % 40) for i in range(40)], m, False))
def potret(pose, tanpa_lantai=()):
    """pose(g) mengatur benda + view() untuk slide g, dan mengembalikan {nama: titik 3D} yang perlu diketahui posisinya di layar"""
    TANPA_LANTAI.update(tanpa_lantai); S.render.resolution_x, S.render.resolution_y = int(720 * SC), int(900 * SC); os.makedirs(out, exist_ok=True); S.render.threads_mode = 'FIXED'; S.render.threads = 2; siap_poles()
    for g in sys.argv[4].split(','):
        show(g); mood(0); bpy.context.view_layer.update(); pts = pose(g) or {}; bpy.context.view_layer.update()
        json.dump({k: [wcv(S, co, p).x * 180, (1 - wcv(S, co, p).y) * 225] for k, p in pts.items()}, open(f'{out}/{g}.json', 'w')); S.render.filepath = f'{out}/{g}.png'; bpy.ops.render.render(write_still=True)
