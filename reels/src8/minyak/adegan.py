"""Minyak goreng terbakar di wajan: jangan disiram air. Dapur, api, penampang wajan, maskot Setetes Air."""
import os, sys; sys.path.insert(0, os.environ.get('MESIN') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../template/reel8bit'))
from dunia import *
BESI = mat('besi', (.035, .038, .055), .35, coat=.5); BAJA = metal('baja', (.62, .65, .70), .28); HITAM = mat('hitam', (.012, .012, .02), .3, coat=.6); NAT = mat('nat', (.006, .05, .04), .9)
UB1 = mat('ubinA', (.02, .34, .20), .35, coat=.3); UB2 = mat('ubinB', (.012, .22, .15), .35, coat=.3); MEJA = mat('meja', (.30, .33, .42), .5); KOMPOR = mat('kompor', (.72, .74, .80), .4, coat=.4)
MINYAK = mat('minyak', (.95, .46, .03), .12, coat=1, emit=.35); AIR = mat('air', (.012, .20, .80), .12, coat=1); UAP = mat('uap', (.90, .97, 1), .9, emit=.35); KULIT = mat('kulit', (.80, .42, .25), .5, sss=.25); BAJU = mat('baju', (.95, .60, .06), .85); LAP = mat('lap', (.70, .02, .22), .9)
GAYUNG = mat('gayung', (.05, .25, .90), .3, coat=.6); MERAH = mat('merah', (.85, .05, .04), .35, coat=.6); PUTIH = mat('putih', (.95, .95, .92), .5)
def nyala(nm, c, k):
    m = mat(nm, c, 1, emit=k); I = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs; I['Base Color'].default_value = (0, 0, 0, 1); I['Specular IOR Level'].default_value = 0; return m      # api: hanya memancar, tidak ikut disinari lampu
A1 = nyala('api1', (1, .045, .0), .75); A2 = nyala('api2', (1, .20, .0), 1.05); A3 = nyala('api3', (1, .56, .01), 1.2); BIRU = nyala('apibiru', (.01, .16, 1), 1.3)

# ---- dapur (tampil di semua adegan kecuali yang tanpa lantai)
grup('floor'); box((16, .3, 11), NAT, (0, 3.2, 4), bev=0); proto = [box((.93, .12, .93), m, (0, 0, -60), bev=.03) for m in (UB1, UB2)]; [foto(o, 'keramik', 2.4, .6, .8, True) for o in proto]
for i in range(-6, 7):
    for j in range(0, 9):
        o = bpy.data.objects.new('ubin', proto[(i + j) % 2].data); col.objects.link(o); o.location = (i, 3.02, j + .5); b = o.modifiers.new('b', 'BEVEL'); b.width = .03; b.segments = 2; reg(o)
foto(box((16, 9, .4), MEJA, (0, -1.4, -.2), bev=.05), 'granit', 3.5, .9, 1); box((3.5, 2.9, .26), KOMPOR, (0, 0, .13), bev=.07); cyl(.95, .06, HITAM, (0, 0, .28)); cyl(.55, .16, BAJA, (0, 0, .34))
for q in (0, PIH): box((2.5, .09, .08), HITAM, (0, 0, .44), (0, 0, q + .78), bev=.02)

# ---- alat: wajan, api
def lidah(m, nm='lidah'):
    P = [(0, 0), (.26, .03), (.40, .13), (.43, .25), (.36, .42), (.24, .60), (.12, .80), (.04, .94), (0, 1)]; n = 20
    v = [(r * math.cos(6.28319 * i / n) + .09 * math.sin(z * 5.2) * z, r * math.sin(6.28319 * i / n), z) for r, z in P for i in range(n)]
    return reg(mesh(nm, v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(P) - 1) for i in range(n)], m))
def api(p, R, z, n=7, besar=1.5, bara=6):
    """kobaran: lidah api 3 lapis (merah, jingga, kuning) + potongan api yang naik"""
    F = []; r0 = random.Random(n * 7 + int(R * 10)); pt = [(0, .1, besar)] + [(R * .62 * math.cos(6.283 * i / (n - 1) + .3), R * .5 * math.sin(6.283 * i / (n - 1) + .3), besar * r0.uniform(.55, .82)) for i in range(n - 1)]
    for i, (x, y, h) in enumerate(pt):
        e = empty(); e.parent = p; e.location = (x, y, z); ph = r0.uniform(0, 6.28)
        for m, s, dy, dz in ((A1, 1, 0, 0), (A2, .74, -.17, -.01), (A3, .46, -.32, -.02)): o = lidah(m); o.parent = e; o.location = (0, dy, dz); o.scale = (s, s * .8, s * (.98 if s == 1 else .92))
        F.append((e, h, ph))
    B = [(par(lidah([A1, A2][i % 2]), p), r0.uniform(-.7, .7) * R, r0.uniform(0, 1), r0.uniform(.12, .24)) for i in range(bara)]
    l = reg(light((0, -1.2, 2.6), (0, .3, .4), 0, 1.4, (1, .42, .10))); l.parent = p; return F, B, l, z, besar
def anim_api(K, t, a=1., miring=0.):
    F, B, l, z, bs = K
    for i, (e, h, ph) in enumerate(F):
        k = 1 + .16 * math.sin(t * 11 + ph) + .10 * math.sin(t * 19 + ph * 2); s = h * max(.001, a)**.55; e.scale = (s * .95, s * .8, h * max(.001, a) * k); e.rotation_euler = (0, miring + .13 * math.sin(t * 7.3 + ph), 0)
        for o in e.children: o.hide_render = a < .03
    for o, x, ph, r in B: k = (t * 1.25 + ph) % 1; o.location = (x * (1 - .3 * k) + miring * k * 2.2, -.1, z + bs * a * (.7 + 1.1 * k)); q = r * (1 - k) * min(1, a) + .001; o.scale = (q, q, q * 2); o.hide_render = a < .15
    l.data.energy = 65 * min(a, 1.6) * (1 + .18 * math.sin(t * 13)); l.hide_render = a < .03
def wajan(g, besar=1.5, bara=6, gagang=-.62):
    grup(g); w = empty(); lathe([(0, 0), (.55, .02), (.95, .20), (1.25, .52), (1.36, .74), (1.42, .75), (1.42, .70), (1.31, .46), (.98, .12), (.55, -.06), (0, -.08)], BESI, w); cyl(1.20, .03, MINYAK, (0, 0, .50), p=w)
    c, s = math.cos(gagang), math.sin(gagang); reg(tube('gagang', [(1.32 * c, 1.32 * s, .66), (1.8 * c, 1.8 * s, .82), (2.7 * c, 2.7 * s, .98)], [.08, .11, .13], HITAM, w)); w.location = (0, 0, .50); return w, api(w, 1.15, .50, 7, besar, bara)

# ---- A: wajan menyala + gayung datang; juga dipakai saat api menyembur (7.95-9.9)
WA, FA = wajan('A', 1.75, 8); GY = empty(); lathe([(0, 0), (.50, 0), (.56, .06), (.68, .92), (.73, .92), (.73, .86), (.62, .0)], GAYUNG, GY); cyl(.62, .03, AIR, (0, 0, .74), p=GY); box((1.5, .22, .12), GAYUNG, (1.35, 0, .84), p=GY, bev=.05)
SEM = []
for i in range(30): a = rnd.uniform(0, 6.28); SEM.append((lidah([A1, A2, A3][i % 3]), a, rnd.uniform(.5, 2.1), rnd.uniform(3.4, 6.2), rnd.uniform(.10, .24), rnd.uniform(0, .75)))

# ---- B: penampang wajan
grup('B'); foto(box((3.9, 1.5, .28), BAJA, (0, .75, -.14), bev=.04), 'granit', 3, .3, .4); [box((.26, 1.5, 2.55), BAJA, (q * 1.82, .75, 1.13), bev=.04) for q in (-1, 1)]; box((3.4, .1, 2.4), HITAM, (0, 1.5, 1.2), bev=0); box((3.4, 1.4, 1.55), MINYAK, (0, .76, .775), bev=.02); box((3.3, .06, .10), mat('panas', (1, .10, .02), .8, emit=1.6), (0, .02, .06), bev=.02)
PB = empty(); FB = api(PB, 1.5, 1.5, 7, 1.0, 4); PB.location = (0, .55, 0)
BB = [reg(lidah(BIRU)) for _ in range(9)]; box((3.3, .5, .22), HITAM, (0, .3, -1.02), bev=.04)
TT = [(sph(1, AIR, seg=28), x, z0, r, d) for x, z0, r, d in [(-.95, 4.2, .24, .0), (-.25, 4.6, .30, .22), (.50, 4.3, .26, .10), (1.10, 4.8, .22, .34), (.12, 5.2, .20, .5), (-.62, 5.4, .19, .55)]]
GB = [(sph(1, UAP, seg=20), i % 6, rnd.uniform(-.34, .34), rnd.uniform(.16, .40), rnd.uniform(0, .75)) for i in range(34)]

# ---- C: maskot Setetes Air di depan kompor
def tetes(g, r):
    e, ey = mascot(g, AIR, r); lathe([(.985 * r, 1.12 * r), (.80 * r, 1.46 * r), (.50 * r, 1.88 * r), (.24 * r, 2.26 * r), (.08 * r, 2.52 * r), (0, 2.60 * r)], AIR, e); sph(.12 * r, PUTIH, (-.42 * r, -.62 * r, 1.52 * r), (.6, .4, 1.3), e); return e, ey
WC, FC = wajan('C', 2.0, 8); MC, EC = tetes('C', .92)
KC = [(sph(1, UAP, seg=24), q * rnd.uniform(1.0, 2.0), rnd.uniform(.1, .9), rnd.uniform(.3, 3.6), rnd.uniform(.28, .62), rnd.uniform(0, 1)) for i in range(20) for q in ((-1) ** i,)]

# ---- D1: dikibas lap
WD, FD = wajan('D1', 1.6, 7); grup('D1'); NX, NZ = 16, 14; LP_ = reg(mesh('lap', [(0, 0, 0)] * ((NX + 1) * (NZ + 1)), [(j * (NX + 1) + i, j * (NX + 1) + i + 1, (j + 1) * (NX + 1) + i + 1, (j + 1) * (NX + 1) + i) for j in range(NZ) for i in range(NX)], LAP)); s_ = LP_.modifiers.new('t', 'SOLIDIFY'); s_.thickness = .05
HD = tangan('D1', KULIT, BAJU, .85)

# ---- D2: wajan diangkat lari
WL, FL = wajan('D2', 1.45, 8, gagang=0.); HL = tangan('D2', KULIT, BAJU, .95); grup('D2'); TP = [(sph(1, A2 if i % 2 else MINYAK, seg=16), rnd.uniform(0, 1), rnd.uniform(-.5, .5), rnd.uniform(.05, .11)) for i in range(12)]

# ---- E1: kenop kompor
grup('E1'); foto(box((9, .3, 9), UB1, (0, 2.6, 3), bev=0), 'keramik', 2.6, .8, 1); box((6, 2.2, 4.9), KOMPOR, (0, 1.1, -1.5), bev=.10); cyl(.80, .20, HITAM, (0, .8, 1.02)); cyl(.62, .10, BAJA, (0, .8, 1.16)); lathe([(0, 1.85), (.75, 1.87), (1.35, 2.15), (1.85, 2.75), (1.95, 3.1)], BESI).location = (0, .8, 0)
cyl(.66, .05, HITAM, (0, -.02, .12), (PIH, 0, 0)); KN = empty(); KN.location = (0, -.05, .12); cyl(.50, .34, MERAH, (0, -.17, 0), (PIH, 0, 0), KN); box((.17, .16, .92), MERAH, (0, -.38, 0), p=KN, bev=.04); box((.08, .05, .36), PUTIH, (0, -.48, .24), p=KN, bev=.01)
for a in (0, PIH): sph(.07, PUTIH, (-.82 * math.sin(a), -.03, .12 + .82 * math.cos(a)))
BE = [reg(lidah(BIRU)) for _ in range(9)]; HE = tangan('E1', KULIT, BAJU, .95)

# ---- E2: ditutup logam
WE, FE = wajan('E2', 1.6, 7)
def tutup(g): grup(g); e = empty(); lathe([(1.47, 0), (1.47, .06), (1.30, .22), (.85, .42), (.40, .52), (0, .54)], BAJA, e); cyl(.10, .16, HITAM, (0, 0, .60), p=e); sph(.20, HITAM, (0, 0, .74), (1, 1, .7), e); return e
TE = tutup('E2'); HT = tangan('E2', KULIT, BAJU, .95)

# ---- F: wajan tertutup + maskot
WF, FF = wajan('F', .1, 0); TF = tutup('F'); TF.location = (0, 0, 1.24); MF, EF = tetes('F', .72)

def nama(t): return 'A' if t < 4.8 or 7.95 <= t < 9.9 else 'B' if t < 7.95 else 'C' if t < 16.05 else 'D1' if t < 17.93 else 'D2' if t < 19.8 else 'E1' if t < 21.68 else 'E2' if t < 24.0 else 'F'
def apibiru(L, t, c, r, h, a):
    for i, o in enumerate(L): q = 6.283 * i / len(L); o.location = (c[0] + r * math.cos(q), c[1] + r * .8 * math.sin(q), c[2]); k = h * a * (1 + .2 * math.sin(t * 17 + i * 2)) + .001; o.scale = (.34 * a + .001, .3 * a + .001, k); o.hide_render = a < .04
def pose(t, g):
    if g == 'A' and t < 4.8:
        for o in GY.children: o.hide_render = False
        for s in SEM: s[0].hide_render = True
        anim_api(FA, t, .85 + .25 * ease(t, 0, 3)); e = ease(t, 1.6, 2.5); ay = .07 * math.sin(t * 5) * (t > 2.4)
        GY.location = (lerp(4.2, 1.02, e), -.75, lerp(3.1, 2.35, e) + ay); GY.rotation_euler = (0, lerp(0, -.42, ease(t, 2.3, 3.1)) + ay, 0)
        u = ease(t, 0, 4.8); view((lerp(-.7, .1, u), lerp(-7.0, -6.5, u), lerp(4.1, 3.7, u)), (lerp(0, .12, u), 0, 1.75), 37)
    elif g == 'A':
        for o in GY.children: o.hide_render = True
        a = t - 7.95; anim_api(FA, t, lerp(1.0, 2.5, eo(t, 7.95, 8.5)) + .15 * math.sin(t * 9))
        for o, an, d, v, r, t0 in SEM:
            q = (a - t0 * .5) % 1.05; o.hide_render = a < t0 * .5; o.location = (math.cos(an) * d * q * 1.5, math.sin(an) * d * q * .8, 1.1 + v * q - 3.2 * q * q); s = r * (1.25 - q); o.scale = (s, s, s * 2); o.rotation_euler = (0, math.cos(an) * d * .3, 0)
        u = eo(t, 7.95, 9.7); view((.1, lerp(-6.6, -8.3, u), lerp(3.4, 3.9, u)), (0, 0, lerp(2.0, 2.65, u)), 36)
    elif g == 'B':
        anim_api(FB, t, .9 + .5 * ease(t, 7.0, 7.9)); T = 6.75
        for i, o in enumerate(BB): o.location = (-1.4 + .35 * i, .25, -.95); o.scale = (.40, .3, .74 + .10 * math.sin(t * 17 + i * 2))
        for o, x, z0, r, d in TT:
            q = max(0, t - 4.85 - d); z = z0 - 4.6 * q * q; dasar = .12 + r; tm = math.sqrt(max(0, (z0 - 1.6)) / 4.6)
            if z < 1.6: z = max(dasar, lerp(1.6, dasar, ease(q, tm, tm + .75)))
            j = .03 * math.sin(t * 50 + x * 9) * ease(t, 6.2, T); o.hide_render = t > T + d * .5; k = 1 + .25 * ease(t, 6.2, T + d * .5); o.location = (x + j, -.10 if z < 1.75 else .35, z); o.scale = (r * k, r * k, r * k * (1.25 if z > 1.7 else .95))
        for o, i, dx, r, ph in GB:
            q = t - T - TT[i][4] * .5 - ph * .7; o.hide_render = q < 0; q = max(0, q); k = eo(q, 0, .7); o.location = (TT[i][1] + dx * (1 + 2 * k), -.16, .35 + 3.0 * q**1.25); s = r * (.3 + 1.25 * k); o.scale = (s, s, s)
        view((0, -7.3, 2.3), (0, .3, 1.55), 37)
    elif g == 'C':
        k = ease(t, 12.2, 12.7); mood(.8 * k); anim_api(FC, t, .8 + 1.05 * k); WC.location = (0, .4, .5)
        a = t - 12.3; b = ease(t, 11.3, 12.3) if a < 0 else max(0, 1 - a / .5); wob = .03 * math.sin(t * 6.7) + (.03 * math.sin(t * 60) * b if a < 0 else 0); s = 1 + .12 * b
        MC.location = (0, -2.35, .28 * abs(math.sin((t - 9.9) * math.pi / .9375)) * (t < 11.2)); MC.scale = (s + wob, s + wob, s - wob); MC.rotation_euler = (0, 0, .16 * math.sin(t * 1.7)); kedip(EC, t)
        for o, x, y, z, r, ph in KC:
            q = eo(t, 12.3 + ph * .5, 13.9 + ph); o.hide_render = t < 12.3 + ph * .5; o.location = (x * q, -2.2 + y, lerp(.9, z + .3, q) + .10 * math.sin(t * 3 + ph * 9)); s = r * (.2 + 1.0 * q) * (1 + .06 * math.sin(t * 5 + ph * 7)); o.scale = (s, s, s * .9)
        u = ease(t, 12.3, 15.8); q = ease(t, 9.9, 11.8); view((0, lerp(lerp(-9.0, -8.2, q), -10.2, u), lerp(2.7, 3.1, u)), (0, -1.6, lerp(1.45, 1.35, u)), 40)
    elif g == 'D1':
        w = math.sin((t - 16.05) * 9.5); w2 = math.sin((t - 16.05) * 9.5 - 1.1); anim_api(FD, t, 1.0 + .35 * abs(w), .30 * w2); hx, hz = .80 + .42 * w, 2.95 + .18 * abs(w)
        for j in range(NZ + 1):
            for i in range(NX + 1):
                u, v = i / NX, j / NZ; LP_.data.vertices[j * (NX + 1) + i].co = (hx - 1.65 * u * (1 - .15 * v) - .50 * v * w2 * v, -1.0 + .16 * math.sin(u * 7 + t * 9) * (.3 + v), hz - .10 - 1.35 * v - .35 * u * u + .10 * math.sin(u * 6 - t * 12) * v)
        LP_.data.update(); HD.location = (hx - .15, -1.05, hz - .05); HD.rotation_euler = (0, math.radians(35), math.pi)
        view((-.3, -7.0, 3.6), (.1, 0, 1.85), 36)
    elif g == 'D2':
        q = (t - 17.93) / 1.87; x = lerp(-1.6, 2.0, q); WL.location = (x, -.6, 1.55 + .16 * abs(math.sin(t * 10))); WL.rotation_euler = (0, .13 * math.sin(t * 10), 0); anim_api(FL, t, 1.15, -.42 + .1 * math.sin(t * 10))
        HL.location = (x + 1.70, -.80, 2.20 + .16 * abs(math.sin(t * 10))); HL.rotation_euler = (0, math.radians(18), math.pi)
        for o, ph, y, r in TP: k = ((t - 17.93) * 1.6 + ph) % 1; o.location = (x - 1.3 - .8 * k, -.6 + y, 2.2 + .5 * k - 2.6 * k * k); o.scale = (r, r, r * 1.3)
        view((x + .75, -7.6, 3.9), (x + .75, 0, 2.35), 34)
    elif g == 'E1':
        k = ease(t, 20.25, 20.95); KN.rotation_euler = (0, -PIH * (1 - k), 0); apibiru(BE, t, (0, .8, 1.12), .72, .75, 1 - ease(t, 20.6, 21.0)); h = ease(t, 19.8, 20.2); HE.location = (lerp(1.6, .42, h), -.62, lerp(-.5, .02, h) + .20 * k); HE.rotation_euler = (math.radians(-25 + 40 * k), math.radians(-28), math.pi)
        view((-.5, -6.2, 1.9), (0, 0, .85), 38)
    elif g == 'E2':
        k = ease(t, 21.8, 22.7); d = ease(t, 22.45, 22.8); TE.location = (lerp(2.8, 0, k), -.05, lerp(3.4, 1.24, ease(t, 22.0, 22.75)) + .02 * math.sin(t * 40) * (22.75 < t < 23.0)); TE.rotation_euler = (0, lerp(-.5, 0, k), 0); anim_api(FE, t, 1.05 * (1 - d))
        p = TE.location; m = ease(t, 23.2, 23.8); HT.location = (p.x - .05 + 2.6 * m, -.25, p.z + .92 + .6 * m); HT.rotation_euler = (0, math.radians(38), math.pi); view((-.2, -6.9, 3.8), (.05, 0, 1.45), 37)
    else:
        for o in FF[0]: 
            for c in o[0].children: c.hide_render = True
        FF[2].hide_render = True; MF.location = (0, -2.3, .20 * abs(math.sin(t * 6.7)) * (t > 25.42)); MF.rotation_euler = (0, 0, .22 * math.sin(t * 2.4)); kedip(EF, t, 1.7); WF.location = (0, .3, .5); TF.location = (0, .3, 1.24); u = ease(t, 24, 26); view((0, lerp(-8.4, -7.9, u), 3.2), (0, -.8, 1.35), 40)

jalan(pose, nama, tanpa_lantai=('B', 'E1'))
