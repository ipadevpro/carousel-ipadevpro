"""Betis terkena knalpot: jangan diolesi pasta gigi. Tokoh: Epidermis, lapisan kulit terluar."""
import os, sys; sys.path.insert(0, os.environ.get("MESIN") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../template/reel8bit"))
import dunia; from dunia import *; from alat import *
dunia.LANGIT = 'city'
KROM = metal('krom', (.75, .76, .80), .20); KARET = mat('karet', (.015, .015, .02), .7); CAT = mat('cat', (.02, .10, .75), .25, coat=1); ASAP = mat('asap', (.62, .62, .68), 1, emit=.12); PASTA = mat('pasta', (.80, .96, .98), .35, coat=.6, emit=.12); TUBE = mat('tube', (.90, .92, .95), .35, coat=.6); BIRU = mat('biru', (.02, .22, .85), .35, coat=.5); EPI = mat('epi', (1, .30, .12), .4, sss=.1, coat=.3); KECAP = mat('kecap', (.045, .014, .008), .12, coat=1); KUN = mat('kuning', (.98, .70, .05), .5); ES = mat('es', (.50, .82, 1), .06, coat=1, alpha=.62); JALAN = mat('jalan', (.20, .16, .30), .9)
ubin((.34, .30, .46), (.20, .17, .32), (.04, .03, .08))
latar('A', mat('tembok', (.78, .40, .20), .9), 'batu', 3.6, 4); grup('A'); lathe_ = lathe
RD = empty(); RD.location = (-1.25, .9, 1.45); RD.rotation_euler = (PIH, 0, 0); lathe([(1.02, -.22), (1.32, -.30), (1.46, -.12), (1.46, .12), (1.32, .30), (1.02, .22), (1.02, -.22)], KARET, RD); lathe([(.92, -.12), (1.04, -.16), (1.04, .16), (.92, .12), (.92, -.12)], KROM, RD); cyl(.24, .6, KROM, (0, 0, 0), p=RD); [box((.07, 2.0, .06), KROM, (0, 0, 0), (0, 0, i * PIH / 2), RD, 0) for i in range(4)]
SP = sph(1, CAT, (-1.1, .9, 3.05), (1.6, .42, .50)); box((2.0, .7, .35), HITAM, (-1.9, .9, 3.45), bev=.14); sph(.26, MERAH, (.45, .9, 3.0), (.7, 1, 1))
KN = empty(); KN.location = (.35, -.25, 1.15); KN.rotation_euler = (0, math.radians(84), 0); lathe([(0, -1.75), (.20, -1.75), (.26, -1.4), (.52, -1.0), (.56, -.6), (.56, 1.35), (.50, 1.5), (.30, 1.55), (.28, 1.3), (0, 1.3)], KROM, KN); lathe([(.575, -.35), (.575, .15)], HITAM, KN); BR = [lathe([(.585, z), (.585, z + .16)], A2, KN) for z in (.45, .85)]; o_ = tube('pipa', [(-1.35, -.2, 1.0), (-2.2, -.1, .9), (-2.9, .3, 1.3), (-3.4, .6, 2.0)], [.2] * 4, KROM); reg(o_)
AS = [(sph(1, ASAP, seg=16), rnd.uniform(0, 1), rnd.uniform(-.3, .3), rnd.uniform(.16, .34)) for _ in range(14)]
def tabung(g):
    grup(g); e = empty(); N = 24; v = []; f = []
    for j, (w, d, z) in enumerate([(.62, .05, 1.9), (.60, .20, 1.2), (.55, .38, .4), (.50, .46, 0), (.24, .24, -.12), (.24, .24, -.3)]): v += [(w * math.cos(6.28319 * i / N), d * math.sin(6.28319 * i / N), z) for i in range(N)]
    for j in range(5): f += [(j * N + i, j * N + (i + 1) % N, (j + 1) * N + (i + 1) % N, (j + 1) * N + i) for i in range(N)]
    par(reg(mesh('tube', v, f, TUBE)), e); box((1.3, .12, .16), BIRU, (0, 0, 1.92), p=e, bev=.03); box((.80, .06, .42), MERAH, (0, -.36, .72), p=e, bev=.02); box((.70, .06, .16), BIRU, (0, -.42, .30), p=e, bev=.02); return e
TA = tabung('A'); PS = [sph(1, PASTA, seg=18) for _ in range(16)]
CELANA = mat('celana', (.03, .06, .22), .9); LUKA = mat('luka', (.85, .05, .03), .4, coat=.4, emit=.10); BT = empty()      # betis yang kena: kaki, celana, sepatu, tanda merah
lathe([(.20, .30), (.21, .55), (.27, .85), (.39, 1.25), (.43, 1.65), (.38, 2.1), (.33, 2.45), (.37, 2.75), (.42, 3.2)], KULIT, BT); lathe([(.60, 2.75), (.64, 2.72), (.62, 3.4), (.70, 7.5)], CELANA, BT); lathe([(.21, .22), (.25, .24), (.25, .72), (.28, .74), (.28, .84), (.22, .84)], PUTIH, BT)
sph(1, HITAM, (0, -.28, .20), (.30, .62, .24), BT); sph(1, PUTIH, (0, -.28, .07), (.33, .66, .09), BT); LK = sph(1, LUKA, (0, -.36, 1.55), (.001,) * 3, BT)
kulit_potong('B'); TB = tabung('B'); PB = [sph(1, PASTA, (-2.5 + i * .27, .4 + .25 * (i % 2), 2.32), (.001,) * 3, seg=18) for i in range(20)]; PN = [(sph(1, (A1, A2, A3)[i % 3], seg=16), rnd.uniform(-2.2, 2.2), rnd.uniform(.2, 1.4), rnd.uniform(.16, .30), rnd.uniform(0, 6)) for i in range(22)]
latar('C', mat('bata', (.72, .30, .20), .8), 'batu', 3.4, 3); MC, EC = mascot('C', EPI, 1.25); grup('C'); PC = [(sph(1, (A1, A2, A3)[i % 3], seg=16), i * .7, rnd.uniform(1.6, 2.6), rnd.uniform(.3, 4.2), rnd.uniform(.14, .32)) for i in range(18)]
latar('D1', mat('d1', (.10, .40, .38), .8), 'keramik', 3.2, 3); grup('D1'); BO = empty(); lathe([(0, 0), (.62, 0), (.68, .1), (.68, 1.7), (.52, 2.15), (.24, 2.5), (.22, 3.0)], KECAP, BO); lathe([(0, 3.45), (.26, 3.42), (.28, 2.95), (.24, 2.9)], MERAH, BO); lathe([(.70, .5), (.70, 1.45)], KUN, BO); box((.62, .1, .5), MERAH, (0, -.68, .98), p=BO, bev=.02); PR = empty(); lathe([(0, 0), (1.0, .02), (1.25, .16), (1.22, .20), (0, .08)], PUTIH, PR); box((1.5, .85, .72), KUN, (0, 0, .46), p=PR, bev=.07); box((.34, .87, .74), mat('kertas', (.92, .92, .96), .6), (.60, 0, .46), p=PR, bev=.05)
latar('D2', mat('d2', (.06, .22, .52), .8), 'keramik', 3.2, 3); grup('D2'); EB = [(box((1, 1, 1), ES, (0, 0, 0), bev=.14), x, y, z, s, r) for x, y, z, s, r in [(-.95, 0, .5, 1.05, .3), (.35, -.25, .5, 1.0, -.4), (1.45, .3, .45, .9, .2), (-.30, .2, 1.45, .95, .6), (.80, .1, 1.40, .85, -.2), (.2, .1, 2.3, .85, .4)]]
latar('E1', mat('e1', (.05, .42, .50), .5), 'keramik', 3.2, 3); K1 = keran('E1', 4.4); HE = tangan('E1', KULIT, BAJU, 1.05); grup('E1'); lathe([(3.4, .2), (2.2, .2), (2.0, 0), (1.2, -.5), (0, -.6)], PUTIH)
latar('E2', mat('e2', (.45, .20, .50), .8), 'papan', 3.2, 4); HK = tangan('E2', KULIT, BAJU, 1.05); grup('E2'); NK = 18; KN2 = reg(mesh('kain', [(0, 0, 0)] * ((NK + 1)**2), [(j * (NK + 1) + i, j * (NK + 1) + i + 1, (j + 1) * (NK + 1) + i + 1, (j + 1) * (NK + 1) + i) for j in range(NK) for i in range(NK)], mat('kain', (.93, .95, .98), .95))); s_ = KN2.modifiers.new('t', 'SOLIDIFY'); s_.thickness = .06
latar('F', mat('f', (.06, .45, .42), .8), 'batu', 3.4, 4); grup('F'); PM = empty(); PM.location = (0, 1.4, 3.6); box((2.6, .2, 1.7), PUTIH, (0, .1, 0), p=PM, bev=.08); palang(MERAH, PM, 1.25, -.05); box((.16, .16, 4), BAJA, (0, 1.7, 1.6)); MF, EF = mascot('F', EPI, .95)
def nama(t): return 'A' if t < 4.8 else 'B' if t < 9.9 else 'C' if t < 16.05 else 'D1' if t < 17.93 else 'D2' if t < 19.8 else 'E1' if t < 21.68 else 'E2' if t < 24.0 else 'F'
def pose(t, g):
    if g == 'A':
        j = .02 * math.sin(t * 70); KN.location = (.35, -.25, 1.15 + j); RD.rotation_euler = (PIH, t * 6, 0)
        for o, p, y, r in AS: q = (t * .8 + p) % 1; o.location = (1.95 + 1.7 * q, -.3 + y * q, 1.05 + 1.2 * q * q); s = r * (.4 + 1.5 * q); o.scale = (s, s, s)
        k = ease(t, .1, .7); BT.location = (lerp(3.2, .32, k) + .05 * math.sin(t * 45) * max(0, 1 - abs(t - .95) / .35), -1.35, 0); q = ease(t, .7, 1.0) * (1 + .10 * math.sin(t * 9)) + .001; LK.scale = (.25 * q, .10 * q, .36 * q)
        e = ease(t, 1.5, 2.3); a = math.radians(42); TA.location = (lerp(3.8, 1.14, e), -2.0, lerp(5, 2.62, e) + .05 * math.sin(t * 8)); TA.rotation_euler = (0, a, 0)
        for i, o in enumerate(PS): q = ease(t, 2.35 + i * .06, 2.6 + i * .06); r = .15 * q + .001; o.location = (.32 + .17 * math.sin(i * 1.9), -1.80 - .03 * (i % 2), 1.98 - i * .055); o.scale = (r, r, r)
        u = ease(t, 0, 4.8); view((lerp(-.7, 0, u), lerp(-9.4, -8.7, u), 3.0), (-.15, 0, 2.15), 38)
    elif g == 'B':
        k = ease(t, 4.9, 6.6); TB.location = (lerp(-2.6, 3.8, k), .1, 3.0 + .8 * ease(t, 6.3, 6.7)); TB.rotation_euler = (0, math.radians(25), 0)
        for i, o in enumerate(PB): q = ease(t, 4.95 + i * .07, 5.2 + i * .07) + .001; o.scale = (.34 * q, .5 * q, .22 * q)
        m = ease(t, 6.4, 7.6)
        for o, x, z, r, p in PN: v = abs(math.sin(t * 2.6 + p)); o.location = (x + .15 * math.sin(t * 3 + p), -.08, lerp(z, .35 + 1.55 * v, m)); s = r * (1 + .35 * m * (1 + .4 * math.sin(t * 9 + p))); o.scale = (s, s * .6, s)
        view((0, -7.0, 3.1), (0, .3, 1.75), 38)
    elif g == 'C':
        k = ease(t, 12.2, 12.6); mood(k * .6); lompat(MC, t, 0, -1.4, 9.9, 1 + .10 * max(0, 1 - abs(t - 12.4) / .4)); kedip(EC, t)
        for o, a, d, z, r in PC: w = a + t * lerp(.4, 1.5, k); s = r * lerp(.4, 1.25, k) * (1 + .2 * math.sin(t * 8 + a)); o.location = (d * math.cos(w), -1.0 + d * .55 * math.sin(w), z * .8); o.scale = (s, s, s)
        view((0, -8.4, 2.6), (0, -.5, 1.7), 40)
    elif g == 'D1': b = abs(math.sin((t - 16.05) * 6.7)); BO.location = (-1.0, 0, .12 * b); BO.rotation_euler = (0, .06 * math.sin(t * 6.7), 0); PR.location = (1.15, -.5, .10 * (1 - b)); PR.rotation_euler = (0, 0, .3); view((.15, -8.2, 3.3), (.15, 0, 1.75), 38)
    elif g == 'D2':
        for i, (o, x, y, z, s, r) in enumerate(EB): q = ease(t, 17.93 + i * .07, 18.2 + i * .07); o.location = (x, y, z + 3 * (1 - q)); o.scale = (s, s, s); o.rotation_euler = (0, 0, r + .03 * math.sin(t * 8 + i))
        view((.2, -7.0, 3.4), (.2, 0, 1.45), 38)
    elif g == 'E1': k = ease(t, 19.8, 20.2); HE.location = (lerp(-1.5, 1.55, k), .05, 1.75 + .03 * math.sin(t * 7)); HE.rotation_euler = (0, math.radians(4), 0); alir(K1, t, 2.05, ease(t, 19.9, 20.3)); view((-.2, -7.4, 3.5), (-.1, 0, 2.45), 38)
    elif g == 'E2':
        HK.location = (1.75, 0, 1.45); HK.rotation_euler = (0, math.radians(3), 0); f = ease(t, 21.9, 23.0)
        for j in range(NK + 1):
            for i in range(NK + 1): u, v = i / NK * 2 - 1, j / NK * 2 - 1; atas = 2.58 - .75 * max(0, abs(v) - .35)**1.3 * 1.9; KN2.data.vertices[j * (NK + 1) + i].co = (-.40 + 1.0 * u, .95 * v * lerp(1, .82, f), lerp(4.2 + .18 * math.sin(u * 4 + t * 5) + .12 * math.sin(v * 5 + t * 4), atas + .03 * math.sin(u * 7 + v * 3), f))
        KN2.data.update(); view((-.3, -7.0, 4.0), (-.1, 0, 1.75), 38)
    else: lompat(MF, t, 0, -1.7, 24.0, 1, .22); kedip(EF, t, 1.7); u = ease(t, 24, 26); view((0, lerp(-9.2, -8.6, u), 2.9), (0, -.4, 2.0), 40)
jalan(pose, nama, tanpa_lantai=('B', 'E1'))
