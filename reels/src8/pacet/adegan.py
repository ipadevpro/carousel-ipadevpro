"""Pacet menempel di kaki: jangan ditarik. Tokoh: Hirudin, zat pengencer di air liur pacet."""
import os, sys; sys.path.insert(0, os.environ.get("MESIN") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../template/reel8bit"))
import dunia; from dunia import *; from alat import *
dunia.LANGIT = 'forest'
HIJAU = mat('hijau', (.05, .30, .08), .9); HIJAU2 = mat('hijau2', (.10, .48, .10), .8); PCT = mat('pacet', (.055, .022, .012), .22, coat=1); GRS = mat('garis', (.62, .22, .03), .4, coat=.6); KAOS = mat('kaus', (.93, .93, .90), .9); SEPATU = mat('sepatu', (.05, .12, .45), .6); HIR = mat('hirudin', (.80, .05, .38), .18, coat=1); SEL = mat('sel', (.75, .02, .03), .35, coat=.5)
ubin((.10, .36, .10), (.05, .22, .07), (.02, .06, .02))
def semak(g):
    latar(g, HIJAU, 'batu', 4.5, 5)
    for i in range(12): sph(rnd.uniform(.7, 1.3), HIJAU2 if i % 2 else HIJAU, (-5.5 + i, 3.4 + rnd.uniform(-.3, .3), rnd.uniform(.2, .8)), (1, .7, 1))
def betis(g):
    semak(g); lathe([(.50, .9), (.56, 1.5), (.78, 2.3), (.98, 3.2), (1.0, 3.9), (.86, 4.8), (.80, 5.6), (.95, 6.6), (1.1, 8.2)], KULIT); lathe([(.60, .3), (.60, 1.35), (.66, 1.40), (.66, 1.62), (.58, 1.66)], KAOS); [lathe([(.625, z), (.625, z + .10)], MERAH) for z in (1.02, 1.2)]; sph(1, SEPATU, (0, -.45, .34), (.72, 1.25, .46)); box((1.4, 2.5, .18), PUTIH, (0, -.45, .08), bev=.06)
    return [sph(1, GRS if i % 4 == 2 else PCT, seg=20) for i in range(21)]
def badan(O, a, b, tebal=.24, lengkung=.5):
    """pacet dari mulut a ke ekor b, melengkung ke arah kamera"""
    a, b = Vector(a), Vector(b); m = (a + b) / 2 + Vector((0, -lengkung, .2 * lengkung)); P = [a.lerp(m, k / 6).lerp(m.lerp(b, k / 6), k / 6) for k in range(7)]; rantai(O, P, lambda u: tebal * (.55 + .75 * math.sin(math.pi * min(1, .12 + u * .95))))
LA = betis('A'); HA = tangan('A', KULIT, BAJU)
latar('C', mat('darah', (.42, .015, .04), .7), 'batu', 3.5, 5); MC, EC = tetes('C', HIR, .95); SC = [(sph(1, SEL, seg=24), rnd.uniform(-3.4, 3.4), rnd.uniform(.4, 2.6), rnd.uniform(.4, 5.6), rnd.uniform(.30, .52), rnd.uniform(0, 6)) for _ in range(26)]
LD = betis('D1'); grup('D1'); GR = empty(); lathe([(0, 0), (.46, 0), (.50, .1), (.42, 1.1), (.40, 1.15)], mat('toples', (.75, .90, 1), .2, coat=1), GR); lathe([(.44, 1.12), (.46, 1.5), (.3, 1.68), (0, 1.7)], BAJA, GR); BT = [(sph(1, PUTIH, seg=10), rnd.uniform(-.35, .35), rnd.uniform(-.3, .3), rnd.uniform(0, 1), rnd.uniform(.05, .085)) for _ in range(50)]
LE = betis('D2'); grup('D2'); KR = empty(); box((.62, .34, 1.3), MERAH, (0, 0, 0), p=KR, bev=.08); box((.62, .34, .36), BAJA, (0, 0, .85), p=KR, bev=.03); AP = [par(lidah(m), KR) for m in (A1, A2, A3)]
LF = betis('E1'); HF = tangan('E1', KULIT, BAJU)
[setattr(o, 'scale', (.001,) * 3) for o in betis('E2')]; grup('E2'); KS = empty(); box((1.25, .22, 1.0), PUTIH, (0, 0, 0), p=KS, bev=.06); [box((1.27, .235, .04), mat('benang', (.70, .80, .85), .9), (0, 0, -.35 + i * .23), p=KS, bev=0) for i in range(4)]; PL = empty(); box((2.0, .16, .62), mat('plester', (.90, .58, .30), .8), (0, 0, 0), p=PL, bev=.07); box((.7, .18, .5), KAOS, (0, -.02, 0), p=PL, bev=.04); HG = tangan('E2', KULIT, BAJU)
semak('F'); TD = mat('tenda', (.95, .38, .03), .7); reg(mesh('tenda', [(-2.9, 2.6, 0), (2.9, 2.6, 0), (0, 2.6, 4.3), (-2.9, .6, 0), (2.9, .6, 0), (0, .6, 4.3)], [(0, 3, 5, 2), (1, 2, 5, 4), (0, 2, 1)], TD, False)); reg(mesh('pintu', [(-2.3, .62, 0), (-.5, .5, 0), (0, .62, 3.7), (2.3, .62, 0), (.5, .5, 0)], [(0, 1, 2), (3, 2, 4)], mat('tenda2', (.98, .62, .08), .7), False)); box((.12, .12, 4.6), HITAM, (0, .5, 2.2)); MF, EF = tetes('F', HIR, .72)
def nama(t): return 'A' if t < 9.9 else 'C' if t < 16.05 else 'D1' if t < 17.93 else 'D2' if t < 19.8 else 'E1' if t < 21.68 else 'E2' if t < 24.0 else 'F'
def pose(t, g):
    if g == 'A':
        n = min(1, t / .9); mz = lerp(2.5, 3.65, n); tail = lerp(1.7, 2.15, ease(t, .1, 1.0)); tr = eo(t, 2.2, 2.9) * (.86 + .14 * math.sin(t * 9)); lk = .9 * abs(math.sin(t * 7)) if t < .9 else .22 * (1 - tr); T = Vector((0, -.86, tail)).lerp(Vector((1.05, -1.75, 2.95)), tr); den = 1 + .10 * math.sin(t * 6)
        badan(LA, (0, -.96, mz), T, .19 * den * (1 - .12 * tr), lk); h = ease(t, 1.4, 2.2); HA.location = T + Vector((lerp(4.5, -.12, h), -.05, lerp(.8, .02, h))); HA.rotation_euler = (0, math.radians(18), math.pi)
        u = ease(t, 0, 4.8); q = ease(t, 4.8, 5.6); w = ease(t, 7.0, 9.6); view(mix(mix((-.4, -8.4, 3.7), (.3, -7.6, 3.4), u), mix((-.1, -6.2, 3.6), (.8, -5.5, 3.2), w), q), mix(mix((0, 0, 2.55), (.35, 0, 2.7), u), (.65, -.8, 2.9), q), 38)
    elif g == 'C':
        k = ease(t, 12.2, 12.6); mood(k * .7); lompat(MC, t, 0, -1.6, 9.9, 1 + .10 * max(0, 1 - abs(t - 12.4) / .4)); kedip(EC, t)
        for o, x, y, z, r, p in SC: v = (x + 3.6 + (t - 9.9) * lerp(.35, 1.9, k)) % 7.2 - 3.6; o.location = (v, y, z + .15 * math.sin(t * 2 + p)); o.scale = (r, r, r * .42); o.rotation_euler = (t * .8 + p, p, t * .5)
        view((0, lerp(-8.6, -8.0, ease(t, 9.9, 12)), 2.4), (0, -.6, 1.75), 40)
    elif g == 'D1':
        badan(LD, (0, -.96, 3.5), (.1 + .35 * math.sin(t * 15), -.95, 2.0 + .15 * math.sin(t * 13)), .20, .5 + .2 * math.sin(t * 17)); GR.location = (.75, -1.5, 5.0 + .22 * abs(math.sin(t * 9))); GR.rotation_euler = (0, math.radians(-138), 0)
        for o, x, y, p, r in BT: q = ((t - 16.05) * 1.7 + p) % 1; o.hide_render = t < 16.2; o.location = (-.25 + x * (.5 + q) + .2 * (1 - q), -1.35 + y, 3.9 - 2.3 * q * q - .3 * q); o.scale = (r, r, r)
        view((-.3, -6.6, 3.6), (.1, -.4, 3.0), 38)
    elif g == 'D2':
        badan(LE, (0, -.96, 3.5), (-.45 + .35 * math.sin(t * 19), -1.1, 2.0 + .2 * math.sin(t * 16)), .20, .6 + .25 * math.sin(t * 21)); KR.location = (lerp(2.6, 1.05, ease(t, 17.93, 18.4)), -1.6, 2.0); KR.rotation_euler = (0, math.radians(-14), 0)
        for i, o in enumerate(AP): s = (1.0, .72, .42)[i]; o.location = (0, -.12 * i, 1.0); o.scale = (s, s * .8, s * (1.25 + .2 * math.sin(t * 17 + i)))
        view((.3, -6.6, 3.4), (.35, -.4, 2.8), 38)
    elif g == 'E1':
        k = ease(t, 20.2, 20.7); j = max(0, t - 20.7); x = -.75 * k - 1.0 * j; z = 3.45 - .15 * k - 4.5 * j * j; badan(LF, (x, -.98 - .5 * j, z), (x - .15, -.95 - .5 * j, z - 1.35), .20, .35 + .2 * math.sin(t * 9)); h = ease(t, 19.8, 20.2); HF.location = (lerp(3.2, .30, h) - .75 * k, -1.18, 3.42); HF.rotation_euler = (0, math.radians(14), math.pi); view((-.2, -6.4, 3.5), (0, -.3, 2.9), 38)
    elif g == 'E2':
        k = ease(t, 21.7, 22.2); m = ease(t, 22.75, 23.05); n = ease(t, 23.05, 23.4); tk = .05 * math.sin(t * 16) * (k > .98) * (1 - m); KS.location = (lerp(2.6, 0, k) + 4 * m, lerp(-2.2, -1.12, k) + tk - m, 3.0); HG.location = (lerp(2.7, .15, k) + 4 * m, lerp(-2.4, -1.32, k) + tk - m, 3.05); HG.rotation_euler = (0, math.radians(18), math.pi); PL.location = (0, lerp(-4.2, -1.05, n), 3.0); PL.rotation_euler = (0, math.radians(-18), 0); PL.scale = (1,) * 3
        for o in PL.children: o.hide_render = n <= 0
        view((-.2, -6.8, 3.5), (0, -.3, 2.8), 38)
    else: lompat(MF, t, 0, -2.0, 24.0, 1, .22); kedip(EF, t, 1.7); u = ease(t, 24, 26); view((0, lerp(-9.0, -8.4, u), 2.9), (0, -.6, 1.85), 40)
jalan(pose, nama)
