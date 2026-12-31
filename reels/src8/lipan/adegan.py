"""Digigit lipan: jangan disayat. Tokoh: Bisa Lipan."""
import os, sys; sys.path.insert(0, os.environ.get("MESIN") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../template/reel8bit"))
import dunia; from dunia import *; from alat import *
dunia.LANGIT = 'interior'
LP = mat('lipan', (.62, .10, .02), .20, coat=1); LP2 = mat('lipan2', (.16, .03, .02), .2, coat=1); KAKI = mat('kakil', (.98, .58, .06), .4, coat=.4); BISA = mat('bisa', (.42, .06, .85), .16, coat=1, emit=.12); BISA2 = mat('bisa2', (.52, .08, .95), .3, emit=.45); KUN = mat('kuning', (.98, .68, .04), .35, coat=.5); PISAU = metal('pisau', (.82, .85, .90), .15); TALI = mat('tali', (.70, .46, .20), .9); JRG = mat('jerigen', (.85, .08, .05), .35, coat=.5); SABUN = mat('sabun', (.98, .42, .62), .3, coat=.6); BUSA = mat('busa', (.95, .97, 1), .4, coat=.5); KOMP = mat('kompres', (.10, .45, .95), .25, coat=.8); BTL = mat('bantal', (.92, .86, .72), .95)
ubin((.52, .27, .11), (.36, .17, .07), (.08, .04, .02), 'kayu')
def lipan(g, n=15, s=1.):
    grup(g); B = []
    for i in range(n):
        e = empty(); sph(.36 * s, LP2 if i % 2 else LP, (0, 0, .34 * s), (1.0, .92, .62), e, 24); K = []
        for q in (-1, 1): l = empty(); l.parent = e; l.location = (0, q * .28 * s, .30 * s); par(reg(tube('k', [(0, 0, 0), (.04 * s, q * .36 * s, .16 * s), (.02 * s, q * .74 * s, -.28 * s)], [.055 * s, .05 * s, .022 * s], KAKI)), l); K.append((l, q))
        B.append((e, K))
    h = empty(); sph(.44 * s, LP, (0, 0, .40 * s), (1.05, 1.0, .72), h, 28)
    for q in (-1, 1): par(reg(tube('sungut', [(.3 * s, q * .15 * s, .5 * s), (.8 * s, q * .4 * s, .9 * s), (1.35 * s, q * .75 * s, .75 * s)], [.05 * s, .04 * s, .02 * s], KAKI)), h); par(reg(tube('taring', [(.28 * s, q * .30 * s, .25 * s), (.62 * s, q * .30 * s, .2 * s), (.78 * s, q * .06 * s, .15 * s)], [.10 * s, .08 * s, .02 * s], HITAM)), h); sph(.11 * s, PUTIH, (.30 * s, q * .20 * s, .62 * s), p=h, seg=16); sph(.06 * s, HITAM, (.38 * s, q * .21 * s, .65 * s), p=h, seg=12)
    return h, B
def merayap(L, jalur, u0, t, s=1.):
    """jalur(u) -> (x, y); kepala di u0, badan mengikuti"""
    h, B = L; f = lambda u: Vector((*jalur(u), 0)); d = f(u0 + .05) - f(u0 - .05); h.location = f(u0); h.rotation_euler = (0, 0, math.atan2(d.y, d.x))
    for i, (e, K) in enumerate(B):
        u = u0 - (.52 + i * .46) * s; d = f(u + .05) - f(u - .05); k = 1 - .45 * max(0, i - 9) / 6; e.location = f(u); e.scale = (k, k, k); e.rotation_euler = (0, 0, math.atan2(d.y, d.x))
        for l, q in K: l.rotation_euler = (.25 * q * max(0, math.sin(t * 14 - i * .9 + (q > 0) * 3.14)), 0, .42 * math.sin(t * 14 - i * .9 + (q > 0) * 3.14))
def cutter(g): grup(g); e = empty(); box((.52, .26, 2.6), KUN, (0, 0, 1.7), p=e, bev=.10); box((.30, .28, .7), HITAM, (0, -.02, 1.9), p=e, bev=.05); reg(par(mesh('mata', [(-.17, -.02, .45), (.17, -.02, .45), (.17, -.02, -.55), (-.17, -.02, -.15), (-.17, .02, .45), (.17, .02, .45), (.17, .02, -.55), (-.17, .02, -.15)], [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], PISAU, False), e)); return e
grup('A'); _ub = [foto(box((.945, .945, .14), mat(f'ubinA{i}', c, .5), (0, 0, -60), bev=.025), 'granit', 2.2, .7, 1, True).data for i, c in enumerate([(.06, .34, .36), (.025, .20, .25)])]; box((29, 21, .1), mat('natA', (.01, .04, .06), .9), (1.5, 4.5, -.13), bev=0)      # lantai dingin khusus adegan 1 supaya lipan menonjol
for i in range(-8, 9):
    for j in range(-6, 15): o = bpy.data.objects.new('uA', _ub[(i + j) % 2]); col.objects.link(o); o.location = (i + .5, j + .5, -.07); b = o.modifiers.new('b', 'BEVEL'); b.width = .025; b.segments = 3; reg(o)
HA = tangan('A', KULIT, BAJU, 1.15); HA.location = (1.75, 1.0, .42); grup('A'); BKK = sph(.26, mat('bengkak', (1, .10, .06), .4, emit=.35), (.35, .80, .95), (1.2, 1, .5)); LA = lipan('A', 15, .82); CA = cutter('A')
kulit_potong('B'); TR = empty(); [par(reg(tube('tr', [(q * .75, 0, 1.6), (q * .62, 0, .7), (q * .25, 0, -.25)], [.22, .17, .03], HITAM)), TR) for q in (-1, 1)]; CB = cutter('B'); grup('B'); TB = [(sph(1, BISA2, seg=16), rnd.uniform(-2.5, 2.5), rnd.uniform(.15, 2.0), rnd.uniform(.10, .26), rnd.uniform(0, 6)) for _ in range(46)]
latar('C', mat('c', (.30, .10, .30), .8), 'batu', 3.5, 4); MC, EC = tetes('C', BISA, .98); grup('C'); TC = [(sph(1, BISA2, seg=18), i * .55, rnd.uniform(1.7, 3.0), rnd.uniform(.3, 4.4), rnd.uniform(.12, .28)) for i in range(20)]
latar('D1', mat('d1', (.08, .36, .40), .8), 'papan', 3.4, 4); HD = tangan('D1', KULIT, BAJU, 1.1); grup('D1'); TL = [lathe([(.44, -.10), (.55, -.10), (.60, 0), (.55, .10), (.44, .10)], TALI) for _ in range(3)]; UJ = reg(tube('ujung', [(-.25, -.45, 2.4), (-.4, -.8, 1.8), (-.1, -.9, 1.2)], [.09, .09, .07], TALI)); SM = sph(.22, TALI, (-.25, -.46, 2.5))
latar('D2', mat('d2', (.42, .36, .10), .8), 'batu', 3.4, 4); grup('D2'); JR = empty(); box((1.9, 1.0, 2.2), JRG, (0, 0, 1.1), p=JR, bev=.22); reg(par(tube('gagang', [(-.65, 0, 2.15), (-.6, 0, 2.75), (.25, 0, 2.75), (.3, 0, 2.15)], [.13] * 4, JRG), JR)); cyl(.24, .5, HITAM, (.68, 0, 2.4), p=JR); box((1.2, .06, 1.0), KUN, (0, -.52, 1.1), p=JR, bev=.03); [par(lidah(m), JR) for m in (A1, A3)]; TJ = [(sph(1, KUN, seg=12), i / 9) for i in range(9)]
latar('E1', mat('e1', (.05, .42, .50), .5), 'keramik', 3.2, 3); K1 = keran('E1', 4.5); HE = tangan('E1', KULIT, BAJU, 1.05); grup('E1'); lathe([(3.4, .2), (2.2, .2), (2.0, 0), (1.2, -.5), (0, -.6)], PUTIH); SB = box((.95, .55, .36), SABUN, (.75, -.9, .42), (0, 0, .3), bev=.14); BS = [(sph(1, BUSA, seg=18), rnd.uniform(-.9, 1.3), rnd.uniform(-.35, .2), rnd.uniform(.12, .28), rnd.uniform(0, 6)) for _ in range(24)]
latar('E2', mat('e2', (.35, .20, .48), .8), 'papan', 3.4, 4); grup('E2'); sph(1, BTL, (.2, .1, .55), (2.6, 1.3, .62)); HK = tangan('E2', KULIT, BAJU, 1.05); grup('E2'); KP = empty(); sph(1, KOMP, (0, 0, 0), (.85, .75, .34), KP); cyl(.20, .16, PUTIH, (0, 0, .36), p=KP); [box((.2, .2, .2), mat('es%d' % i, (.70, .92, 1), .1, coat=1), (-.4 + i * .4, -.62, .06), (.4, i, .2), KP, .04) for i in range(3)]
latar('F', mat('f', (.10, .42, .36), .8), 'batu', 3.4, 4); grup('F'); P3 = empty(); P3.location = (0, .9, 0); box((3.4, 1.2, 2.2), PUTIH, (0, 0, 1.1), p=P3, bev=.16); reg(par(tube('gg', [(-.7, 0, 2.2), (-.65, 0, 2.75), (.65, 0, 2.75), (.7, 0, 2.2)], [.12] * 4, MERAH), P3)); PX = empty(); PX.parent = P3; PX.location = (0, -.62, 1.62); palang(MERAH, PX, 1.0); MF, EF = tetes('F', BISA, .54)
def nama(t): return 'A' if t < 4.8 else 'B' if t < 9.9 else 'C' if t < 16.05 else 'D1' if t < 17.93 else 'D2' if t < 19.8 else 'E1' if t < 21.68 else 'E2' if t < 24.0 else 'F'
def pose(t, g):
    if g == 'A':
        merayap(LA, lambda u: (u * .86, .42 * math.sin(u * 1.15) - .75), lerp(.6, 2.35, eo(t, -.4, 3.0)) + .06 * math.sin(t * 6), t, .82); BKK.scale = [v * (ease(t, .5, 1.0) + .001) * (1 + .1 * math.sin(t * 9)) for v in (1.2, 1, .5)]; e = ease(t, 1.6, 2.35); CA.location = (lerp(3.2, .55, e), .55, lerp(4.5, 1.65, e) + .10 * math.sin(t * 9)); CA.rotation_euler = (0, math.radians(24), 0)
        u = ease(t, 0, 4.8); view((lerp(-.6, .1, u), lerp(-6.6, -6.0, u), lerp(6.0, 5.2, u)), (0, .1, .5), 36)
    elif g == 'B':
        k = ease(t, 4.8, 5.3) * (1 - ease(t, 5.9, 6.4)); TR.location = (0, -.05, 4.6 - 2.45 * k); v = eo(t, 5.3, 7.4)
        for o, x, z, r, p in TB: o.hide_render = t < 5.3; o.location = (x * v + .05 * math.sin(t * 3 + p), -.10, lerp(1.9, z, v) + .05 * math.sin(t * 4 + p)); s = r * (.4 + .8 * v) * (1 + .15 * math.sin(t * 6 + p)); o.scale = (s, s * .6, s)
        c = ease(t, 7.35, 7.8); CB.location = (lerp(3.4, .9, c) + .10 * math.sin(t * 12) * (t > 7.8), -.4, lerp(5, 2.9, c)); CB.rotation_euler = (0, math.radians(20), 0); view((0, -7.0, 3.1), (0, .3, 1.8), 38)
    elif g == 'C':
        k = ease(t, 12.2, 12.6); mood(k * .8); lompat(MC, t, 0, -1.5, 9.9, 1 + .10 * max(0, 1 - abs(t - 12.4) / .4)); kedip(EC, t)
        for o, a, d, z, r in TC: w = a + t * .5; q = lerp(.55, 1.15, k); s = r * (1 + .2 * math.sin(t * 7 + a)); o.location = (d * q * math.cos(w), -.8 + d * q * .5 * math.sin(w), z * .9); o.scale = (s, s, s * 1.15)
        view((0, -8.6, 2.6), (0, -.5, 1.8), 40)
    elif g == 'D1':
        HD.location = (2.1, 0, 1.9); HD.rotation_euler = (0, math.radians(3), 0); k = 1 - .10 * abs(math.sin(t * 8))
        for i, o in enumerate(TL): o.location = (-.45 + i * .2, 0, 2.52); o.rotation_euler = (0, PIH, 0); o.scale = (k * .80, k * .80, 1)
        view((-.2, -6.6, 3.4), (.1, 0, 1.85), 38)
    elif g == 'D2':
        JR.location = (.1, 0, .05); JR.rotation_euler = (0, .06 * math.sin(t * 7), 0)
        for i, o in enumerate([c for c in JR.children if c.name.startswith('lidah')]): s = (.95, .5)[i]; o.location = (0, -.60 - .06 * i, .72); o.scale = (s, .06, s * (.85 + .06 * math.sin(t * 15)))
        for o, p in TJ: q = ((t - 17.93) * 1.4 + p) % 1; o.location = (1.05 + .5 * q, -.1, 2.6 + .5 * q - 3 * q * q); s = .11; o.scale = (s, s, s * 1.4)
        view((.1, -7.0, 3.0), (.1, 0, 1.6), 38)
    elif g == 'E1':
        k = ease(t, 19.8, 20.2); HE.location = (lerp(-1.5, 1.5, k), .05, 1.85 + .04 * math.sin(t * 9)); HE.rotation_euler = (0, math.radians(4), 0); alir(K1, t, 2.15, ease(t, 19.9, 20.3))
        for o, x, y, r, p in BS: q = ease(t, 20.2 + p * .08, 20.7 + p * .08) + .001; s = r * q * (1 + .1 * math.sin(t * 8 + p)); o.location = (x, y - .25, 2.05 + .12 * math.sin(p * 3)); o.scale = (s, s, s)
        view((-.1, -7.4, 3.5), (0, 0, 2.45), 38)
    elif g == 'E2': HK.location = (1.75, -.1, 1.55); HK.rotation_euler = (0, math.radians(6), 0); k = ease(t, 21.8, 22.5); KP.location = (.2, -.15, lerp(5, 2.12, k)); s = 1 + .08 * math.sin(math.pi * min(1, max(0, t - 22.5) / .3)); KP.scale = (s, s, 2 - s); view((-.2, -7.0, 3.7), (0, 0, 1.6), 38)
    else: lompat(MF, t, 0, -1.5, 24.0, 1, .22); kedip(EF, t, 1.7); u = ease(t, 24, 26); view((0, lerp(-9.0, -8.4, u), 3.0), (0, -.4, 1.7), 40)
jalan(pose, nama, tanpa_lantai=('A', 'B', 'E1'))
