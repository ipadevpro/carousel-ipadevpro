"""Gigi permanen copot utuh: jangan digosok sabun, simpan di susu. Lapangan sekolah, gigi berserat hidup, jam, segelas susu, klinik."""
import os, sys; sys.path.insert(0, os.environ.get('MESIN') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../template/reel8bit'))
from dunia import *
import dunia; dunia.LANGIT = 'courtyard'
LAPANG = mat('lapangan', (.62, .045, .05), .8); GARIS = mat('garis', (.90, .88, .84), .7); LANGITB = mat('langitb', (.06, .36, .95), .9, emit=.55); RUMPUT = mat('rumput', (.05, .38, .06), .9); HITAM = mat('hitam', (.012, .012, .02), .3, coat=.6)
MAHK = mat('mahkota', (.93, .93, .90), .22, coat=.8); AKAR = mat('akar', (.88, .62, .26), .45); SERAT = mat('serat', (.95, .05, .30), .5, emit=.35); KERING = mat('kering', (.16, .15, .18), .9)
KULIT = mat('kulit', (.80, .42, .25), .5, sss=.25); BAJU = mat('baju', (.04, .22, .75), .85); SABUN = mat('sabun', (.02, .62, .55), .25, coat=.8); BUSA = mat('busa', (.88, .96, 1), .3, coat=.6, emit=.15); TISU = mat('tisu', (.86, .86, .92), .95)
SUSU = mat('susu', (.95, .94, .92), .35, emit=.12); GELAS = mat('gelas', (.75, .92, 1), .04, coat=1, alpha=.16); JAMK = mat('jam', (.98, .55, .02), .5); ORANYE = mat('bola', (.90, .20, .02), .6); BIRU = mat('biru', (.02, .20, .80), .5); UNGU = mat('ungu', (.10, .03, .30), .9); TOSKA = mat('toska', (.01, .36, .40), .8); KUNING = mat('kuning', (.95, .42, .01), .8); MEJA = mat('meja', (.10, .16, .42), .5)

# ---- lapangan sekolah
grup('floor'); foto(box((30, 24, .2), LAPANG, (0, 4, -.1), bev=0), 'batu', 4, .8, 1.1); [box((.22, 24, .02), GARIS, (x, 4, .005), bev=0) for x in (-2.6, 5.0)]; box((30, .22, .02), GARIS, (0, 3.2, .006), bev=0)
box((60, .1, 30), LANGITB, (0, 17, 8), bev=0); [sph(rnd.uniform(1.2, 1.9), RUMPUT, (-12 + i * 1.7, 12, .7), (1, .8, .9), seg=20) for i in range(15)]
[sph(r, mat('awan', (1, 1, 1), .9, emit=.9), (x, 15, z), (1.3, .3, .8)) for x, z, r in [(-4.6, 9.0, .9), (-3.5, 9.4, 1.2), (-2.3, 9.0, .9), (3.0, 11.0, .8), (4.0, 11.3, 1.1), (5.0, 11.0, .8)]]

# ---- gigi seri permanen: satu akar; titik nol di tengah
RING = [(0, .02, .02), (.05, .12, .11), (.30, .21, .20), (.70, .30, .27), (1.05, .35, .30), (1.15, .39, .33), (1.40, .52, .36), (1.75, .60, .32), (2.02, .60, .24), (2.14, .54, .17), (2.18, .36, .08), (2.19, .02, .01)]
def rx(z):
    for (a, p, q), (b, r, s) in zip(RING, RING[1:]):
        if z <= b: k = (z - a) / (b - a); return lerp(p, r, k), lerp(q, s, k)
    return RING[-1][1:]
def ring(R, m, n=36):
    v = [(a * math.copysign(abs(math.cos(6.28319 * i / n))**.85, math.cos(6.28319 * i / n)), b * math.copysign(abs(math.sin(6.28319 * i / n))**.85, math.sin(6.28319 * i / n)), z - 1.1) for z, a, b in R for i in range(n)]
    return reg(mesh('gigi', v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(R) - 1) for i in range(n)], m))
def gigi(g, serat=True, wajah=False):
    grup(g); e = empty(); par(ring(RING[:6], AKAR), e); par(ring(RING[5:], MAHK), e); S_ = []; ey = []; r0 = random.Random(7)
    if serat:
        for j, z in enumerate((.18, .34, .50, .66, .82, .98)):
            for i in range(9):
                a = 6.283 * (i + .5 * (j % 2)) / 9; p, q = rx(z); h = empty(); h.parent = e; h.location = (p * math.cos(a), q * math.sin(a), z - 1.1); l = r0.uniform(.24, .36); o = [cyl(.034, l, m, (l / 2, 0, 0), (0, PIH, 0), h, .012, 8) for m in (SERAT, KERING)]; S_.append((h, a, z, r0.uniform(0, 6.28), o))
    if wajah:
        for q in (-1, 1):
            ey.append(sph(.105, HITAM, (q * .23, -.345, .58), (.85, .4, 1.15), e)); ey.append(sph(.036, mat('kilau', (1, 1, 1), .3, emit=3), (q * .23 - .03, -.395, .63), p=e)); sph(.075, mat('pipi', (1, .10, .25), .6, emit=.4), (q * .42, -.285, .40), (1, .35, .6), e)
        reg(tube('mulut', [(x, -.375 - .02, .43 - .07 * (1 - (x / .13)**2)) for x in (-.13, -.07, 0, .07, .13)], [.030] * 5, HITAM, e))
    return e, S_, ey
def serat(S_, t, hidup):
    """hidup(sudut, z) -> 1 segar, 0 kering, negatif = hilang"""
    for h, a, z, ph, o in S_:
        l = hidup(a, z); k = max(0, l); h.rotation_euler = (0, lerp(1.25, .10, k) + .28 * k * math.sin(t * 5 + ph), a); s = max(.001, lerp(.75, 1, k)) if l >= 0 else .001; h.scale = (s, s, s); o[0].hide_render = l < .5; o[1].hide_render = not 0 <= l < .5
def busa(g, n, r0=.07, r1=.2): grup(g); return [(sph(1, BUSA, seg=20), rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(r0, r1), rnd.uniform(0, 1)) for _ in range(n)]
def latar(g, c, m=None, tekstur='kayu'):
    grup(g); foto(box((16, .3, 16), c, (0, 4.5, 3), bev=0), 'papan', 4, .5, .8)
    if m: foto(box((16, 9, .3), m, (0, .4, -.15), bev=.05), tekstur, 4, .8, 1)

# ---- A: jatuh di lapangan, sabun datang
GA, SA, _ = gigi('A'); grup('A'); BL = sph(.95, ORANYE, (-2.2, 4.4, .95))
for r in ((0, 0, 0), (PIH, 0, 0), (0, PIH, 0)): bpy.ops.mesh.primitive_torus_add(major_radius=.95, minor_radius=.03, location=(-2.2, 4.4, .95), rotation=r); o = bpy.context.object; o.data.materials.append(HITAM); reg(o)
SBA = empty(); box((1.35, .85, .48), SABUN, p=SBA, bev=.17); BA = busa('A', 16); HA = tangan('A', KULIT, BAJU, .95)
# ---- B: akar dari dekat, digosok sabun
latar('B', UNGU); GB, SB, _ = gigi('B'); grup('B'); SBB = empty(); box((1.0, .55, .62), SABUN, p=SBB, bev=.17); BB = busa('B', 30, .05, .17)
# ---- B2: dibungkus tisu
latar('B2', TOSKA, MEJA); GC, SC, _ = gigi('B2'); grup('B2'); NT = 26; TS_ = reg(mesh('tisu', [(0, 0, 0)] * (NT + 1)**2, [(j * (NT + 1) + i, j * (NT + 1) + i + 1, (j + 1) * (NT + 1) + i + 1, (j + 1) * (NT + 1) + i) for j in range(NT) for i in range(NT)], TISU)); TS_.modifiers.new('s', 'SOLIDIFY').thickness = .03
# ---- C: maskot + jam
MC, SM, EC = gigi('C', wajah=True); grup('C'); JM = empty(); cyl(2.35, .30, HITAM, (0, 0, 0), (PIH, 0, 0), JM, v=64); cyl(2.10, .34, JAMK, (0, -.03, 0), (PIH, 0, 0), JM, v=64)
for i in range(12): a = i * math.pi / 6; box((.14, .08, .42 if i % 3 == 0 else .24), HITAM, (1.78 * math.sin(a), -.24, 1.78 * math.cos(a)), (0, a, 0), JM, .01)
JR = [empty(), empty()]; [par(q, JM) for q in JR]; box((.17, .06, 1.1), HITAM, (0, -.27, .5), p=JR[0], bev=.02); box((.11, .06, 1.6), mat('merah', (.80, .02, .04), .4), (0, -.33, .72), p=JR[1], bev=.02); sph(.16, HITAM, (0, -.32, 0), p=JM)
# ---- D1: pegang mahkotanya
GD, SD, _ = gigi('D1'); HD = tangan('D1', KULIT, BAJU, .95)
# ---- D2: dibilas susu
latar('D2', KUNING); GE, SE, _ = gigi('D2'); HE = tangan('D2', KULIT, BAJU, .95); grup('D2'); KT = empty(); box((1.15, 1.0, 1.7), BIRU, (0, 0, 0), p=KT, bev=.04); box((1.17, 1.02, .55), SUSU, (0, 0, -.2), p=KT, bev=.04); box((1.12, .12, .4), BIRU, (0, 0, 1.05), p=KT, bev=.02); [box((1.1, .72, .06), BIRU, (0, q * .27, .92), (q * -.75, 0, 0), KT, 0) for q in (-1, 1)]
AL = [(sph(1, SUSU, seg=20), rnd.uniform(0, 1), rnd.uniform(-1, 1)) for _ in range(46)]; TE_ = [(sph(1, SUSU, seg=16), rnd.uniform(0, 1), rnd.uniform(-1, 1), rnd.uniform(.05, .12)) for _ in range(18)]
# ---- E1: segelas susu
def gelas(g):
    grup(g); e = empty(); lathe([(0, .02), (.78, .02), (.84, .10), (1.05, 2.5), (1.0, 2.5), (.80, .16), (0, .14)], GELAS, e); lathe([(0, .16), (.78, .16), (.955, 1.86), (0, 1.86)], SUSU, e); return e
latar('E1', KUNING, MEJA); GLE = gelas('E1'); GF, SF, _ = gigi('E1'); grup('E1'); PC = [(sph(1, SUSU, seg=16), rnd.uniform(0, 6.28), rnd.uniform(.5, 1.6), rnd.uniform(2.6, 4.6), rnd.uniform(.06, .14)) for _ in range(26)]
# ---- E2: klinik gigi
grup('E2'); foto(box((30, 24, .2), RUMPUT, (0, 4, -.1), bev=0), 'batu', 4, .6, 1); box((2.0, 16, .04), GARIS, (0, 0, .02), bev=0); box((60, .1, 30), LANGITB, (0, 17, 8), bev=0); DD = mat('dinding', (.80, .84, .90), .7)
foto(box((4.6, 3, 3.3), DD, (0, 4.2, 1.65), bev=.05), 'papan', 3.5, .3, .6); box((5.0, 3.4, .34), TOSKA, (0, 4.2, 3.45), bev=.05); box((1.3, .12, 2.0), TOSKA, (0, 2.66, 1.0), bev=.03); box((1.0, .14, 1.0), mat('kacap', (.10, .45, .85), .1, coat=1), (0, 2.62, 1.3), bev=.02); [box((.95, .12, .95), mat('kacaj', (.10, .45, .85), .1, coat=1), (q * 1.5, 2.66, 1.7), bev=.03) for q in (-1, 1)]
box((2.2, .2, 2.0), BIRU, (0, 2.6, 4.75), bev=.12); PN, _, _ = gigi('E2', False); PN.location = (0, 2.40, 4.75); PN.scale = (.80, .5, .80); GLK = gelas('E2'); GK, SK, _ = gigi('E2')
# ---- F: penutup
GLF = gelas('F'); GLF.location = (1.12, .8, 0); MF, SMF, EF = gigi('F', wajah=True); GSU, _, _ = gigi('F', False); GSU.scale = (.42, .5, .30)

def nama(t): return 'A' if t < 4.8 else 'B' if t < 7.95 else 'B2' if t < 9.9 else 'C' if t < 16.05 else 'D1' if t < 17.93 else 'D2' if t < 19.8 else 'E1' if t < 21.68 else 'E2' if t < 24.0 else 'F'
def mata(ey, t, tiap=1.9): bl = 1 if (t % tiap) > .12 else .12; ey[0].scale.z = ey[2].scale.z = 1.15 * bl; ey[1].scale = ey[3].scale = (1 if bl == 1 else .01,) * 3
segar = lambda a, z: 1
def pose(t, g):
    if g == 'A':
        k = min(1, t / .5); a = max(0, t - .5); h = lerp(4.2, .42, k * k) if t < .5 else .42 + .9 * abs(math.sin(math.pi * min(1, a / .5))) * (a < .5) + .3 * abs(math.sin(math.pi * min(1, max(0, a - .5) / .3))) * (.5 < a < .8)
        q = eo(t, .5, 1.3); GA.location = (lerp(-.2, .0, q), 0, h); GA.rotation_euler = (lerp(.4, PIH * .92, q), lerp(-3.2, 0, min(1, t / 1.3)), lerp(.2, -.62, q)); serat(SA, t, segar)
        e = ease(t, 1.7, 2.5); w = .16 * math.sin(t * 13) * (t > 2.4); x, y, z = lerp(4.6, .80, e) + w, .1 + w * .5, lerp(2.6, 1.30, e); SBA.location = (x, y, z); SBA.rotation_euler = (.2, .32, .35); HA.location = (x - .25, y - .05, z + .32); HA.rotation_euler = (0, math.radians(32), math.pi)
        for o, u, v, r, ph in BA: o.hide_render = t < 2.4 + ph; o.location = (.55 + u * .75, -.15 + v * .55, .85 + .25 * (u * v)); s = r * eo(t, 2.4 + ph, 2.9 + ph) + .001; o.scale = (s, s, s)
        u = ease(t, 0, 4.8); view((lerp(-.5, .2, u), lerp(-6.6, -6.0, u), lerp(5.2, 4.7, u)), (.15, .6, .55), 38)
    elif g == 'B':
        k = ease(t, 6.35, 6.75); w = math.sin((t - 6.4) * 11); GB.location = (0, 0, 1.75); GB.scale = (1.75,) * 3; GB.rotation_euler = (0, .05 * math.sin(t * 2), .15 * math.sin(t * 1.3)); zs = lerp(1.6, .55, ease(t, 6.7, 7.8)); SBB.location = (lerp(3.2, .15, k) + .55 * w * k, -.95, zs); SBB.rotation_euler = (0, .12 * w, 0)
        serat(SB, t, lambda a, z: -1 if math.sin(a) < .35 and (z - 1.1) * 1.75 + 1.75 > zs - .1 and t > 6.7 else 1)
        for o, u, v, r, ph in BB: o.hide_render = t < 6.7 + ph; o.location = (u * .85, -.72 + .1 * v, lerp(1.75, .35, ph) + .2 * v - .2 * max(0, t - 6.7 - ph)); s = r * eo(t, 6.7 + ph, 7.1 + ph) * 1.2 + .001; o.scale = (s, s, s)
        u = ease(t, 4.8, 6.3); view((0, lerp(-7.4, -6.6, u), 1.7), (0, 0, lerp(1.9, 1.45, u)), 36)
    elif g == 'B2':
        k = ease(t, 8.0, 9.1); GC.location = (0, 0, .62); GC.scale = (1.35,) * 3; GC.rotation_euler = (PIH * .9, 0, -.95); serat(SC, t, lambda a, z: 1 - ease(t, 8.5 + z * .5, 9.0 + z * .5))
        for j in range(NT + 1):
            for i in range(NT + 1):
                x, y = (i / NT - .5) * 5.0, (j / NT - .5) * 5.0; d = math.hypot(x, y); q = max(0, d - 1.25); f = k * .95; an = math.atan2(y, x); TS_.data.vertices[j * (NT + 1) + i].co = (x - f * .62 * q * math.cos(an), y - f * .62 * q * math.sin(an), .05 + f * .75 * q + .06 * math.sin(x * 5 + y * 3) * (.4 + q) + .05 * math.sin(an * 9) * q)
        TS_.data.update(); view((-.3, -6.2, 5.0), (0, 0, .70), 37)
    elif g == 'C':
        k = ease(t, 12.2, 12.7); mood(.55 * k); a = t - 12.3; b = max(0, 1 - a / .5) if a > 0 else 0; MC.location = (0, -1.6, 1.62 + .22 * abs(math.sin((t - 9.9) * math.pi / .9375)) * (t < 12.3) + .02 * math.sin(t * 50) * (t > 13.4)); s = 1.42 + .12 * b; MC.scale = (s * 1.08, s, s); MC.rotation_euler = (0, .07 * math.sin(t * 3.3), .16 * math.sin(t * 1.7)); mata(EC, t)
        serat(SM, t, lambda a, z: 1 - ease(t, 12.9 + z * 1.6, 13.6 + z * 1.6)); q = ease(t, 12.25, 12.9); JM.location = (0, 1.6, lerp(9.5, 2.75, q)); u = max(0, t - 12.3); JR[1].rotation_euler = (0, 5.2 * u, 0); JR[0].rotation_euler = (0, .9 + 5.2 * u / 12, 0)
        u = ease(t, 12.3, 15.8); view((0, lerp(-8.6, -9.6, u), lerp(2.6, 3.0, u)), (0, -.8, lerp(1.75, 1.65, u)), 40)
    elif g == 'D1':
        k = ease(t, 16.05, 16.6); n = ease(t, 16.8, 17.5); z = 1.15 + .7 * n; GD.location = (0, 0, z); GD.scale = (1.25,) * 3; GD.rotation_euler = (0, .10 * math.sin(t * 5) * n, .1); serat(SD, t, segar); HD.location = (lerp(3.2, .30, k), -.34, lerp(3.9, z + 1.02, k)); HD.rotation_euler = (0, math.radians(42), math.pi)
        view((-.3, -7.8, 3.3), (.2, 0, 2.45), 37)
    elif g == 'D2':
        GE.location = (-.35, 0, 1.35 + .04 * math.sin(t * 6)); GE.scale = (1.2,) * 3; GE.rotation_euler = (0, -.85, 0); serat(SE, t, segar); HE.location = (-1.62, -.34, 2.32 + .04 * math.sin(t * 6)); HE.rotation_euler = (0, math.radians(38), 0)
        e = ease(t, 17.93, 18.35); KT.location = (lerp(3.4, 1.55, e), 0, 3.35); KT.rotation_euler = (0, lerp(-.6, -1.85, e), 0); on = t > 18.3
        for o, ph, v in AL: q = ((t * 1.9 + ph) % 1); o.hide_render = not on or t - 18.3 < q * .5; o.location = (lerp(.55, .28, q**.8), -.08 + .03 * v, lerp(3.05, 1.05, q**1.7)); s = .17 - .04 * q; o.scale = (s, s, s * 1.7)
        for o, ph, v, r in TE_: q = ((t * 1.6 + ph) % 1); o.hide_render = not on or t - 18.6 < q * .6; o.location = (.30 + v * .75 * q, -.15 + .2 * v, .95 + .5 * q - 2.6 * q * q); o.scale = (r, r, r * 1.3)
        view((-.2, -7.8, 2.6), (-.12, 0, 2.05), 36)
    elif g == 'E1':
        hit = 20.35; a = max(0, t - hit); k = min(1, max(0, (t - 19.8) / (hit - 19.8))); z = lerp(4.9, 2.35, k * k) if t < hit else 2.15 + .30 * math.exp(-2.2 * a) * math.cos(a * 11) + .03 * math.sin(t * 4); GF.location = (0, 0, z); GF.rotation_euler = (0, .16 * math.sin(t * 3), .25); serat(SF, t, segar)
        for o, an, d, v, r in PC: o.hide_render = not 0 < a < .85; o.location = (math.cos(an) * (.4 + d * a), math.sin(an) * (.4 + d * a) * .7, 1.9 + v * a - 5.2 * a * a); o.scale = (r, r, r * 1.2)
        view((-.2, -6.8, 3.4), (0, 0, 1.75), 37)
    elif g == 'E2':
        k = ease(t, 21.68, 23.4); y = lerp(-3.4, .4, k); h = .35 * abs(math.sin((t - 21.68) * 7)) * (t < 23.4); GLK.location = (0, y, h); GLK.scale = (.72,) * 3; GK.location = (0, y, h + 1.62); GK.scale = (.72,) * 3; GK.rotation_euler = (0, .1 * math.sin(t * 7), .2); serat(SK, t, segar)
        view((-.2, -10.6, 3.9), (0, 0, 3.25), 40)
    else:
        u = ease(t, 24, 26); s = ease(t, 25.3, 25.6); MF.location = (-.50, -1.2, 1.42 + .20 * abs(math.sin(t * 6.7)) * (t > 25.42)); MF.scale = (1.35, 1.25, 1.25); MF.rotation_euler = (0, .08 * math.sin(t * 2.4), .15); mata(EF, t, 1.7); serat(SMF, t, segar); GSU.location = (1.12, .6, 2.12); view((0, lerp(-8.4, -7.9, u), 3.0), (0, -.6, 1.45), 40)

jalan(pose, nama, tanpa_lantai=('B', 'B2', 'D2', 'E1', 'E2'))
