"""Raksa: termometer pecah, jangan disapu. Contoh lengkap adegan 3D reel 8-bit."""
import os, sys; sys.path.insert(0, os.environ.get('MESIN') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../template/reel8bit'))
from dunia import *
HG = metal('raksa', (.95, .96, 1), .10); STEEL = metal('besi', (.6, .62, .66), .25)
GLASS = mat('kaca', (.80, .95, 1), .04, coat=1, alpha=.15); JGL = mat('kacatoples', (.85, .97, 1), .03, coat=1, alpha=.10); WHITEM = mat('putih', (.90, .88, .80), .5); BLACK = mat('hitam', (.01, .01, .015), .15, coat=1)
CARD = mat('karton', (.55, .32, .14), .9, bump=.15, scale=14, var=(.62, .38, .18)); GLOVE = mat('sarung', (.90, .07, .30), .4, coat=.2, bump=.08, scale=8); SHIRT = mat('kaos', (.85, .45, .08), .9)
RED = mat('merah', (.80, .06, .05), .35, coat=.6); YELM = mat('kuning', (.95, .55, .05), .35, coat=.6); GRILL = mat('abu', (.10, .11, .14), .5)
ubin()

# ---- A: termometer
grup('A'); TH = empty(); PA, PB = empty(), empty(); PA.parent = PB.parent = TH
R0 = .16; TUB = mat('tabung', (.93, .80, .48), .5); HGD = mat('kolom', (.10, .12, .20), .4)
def rod(x0, x1, p, bulb):
    cyl(R0, x1 - x0, TUB, ((x0 + x1) / 2, 0, 0), (0, PIH, 0), p); cyl(.03, x1 - x0 - .06, HGD, ((x0 + x1) / 2, -.05, .135), (0, PIH, 0), p)
    for k in range(int((x1 - x0 - .1) / .15)): box((.035, .12 if k % 3 == 0 else .07, .03), BLACK, (x0 + .12 + k * .15, .07, .135), p=p, bev=0)
    if bulb: sph(.15, HG, (x0 - .16, 0, 0), (1.6, .95, .95), p)
    else: sph(R0, TUB, (x1, 0, 0), (.8, 1, 1), p)
rod(-1.15, -.15, PA, True); rod(-.15, 1.35, PB, False)
SH = []
for i in range(16):
    a, b = rnd.uniform(.05, .13), rnd.uniform(.04, .10); o = reg(mesh('s', [(-a, -b, 0), (a, -b * .3, .01), (a * .2, b, .03), (-a, -b, .02), (a, -b * .3, .03), (a * .2, b, .05)], [(0, 2, 1), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)], GLASS, False)); an = rnd.uniform(0, 6.28); SH.append((o, an, rnd.uniform(.35, 1.5), rnd.uniform(0, 6)))
BA = []
for i in range(34):
    an = rnd.uniform(0, 6.28); r = .20 if i == 0 else .15 if i < 3 else rnd.choice([.05, .06, .08, .1]); BA.append((sph(1, HG), an, rnd.uniform(.5, 1.75) if i else .25, r))

# ---- sapu
def broom(g, bm=RED):
    grup(g); e = empty()
    cyl(.075, 6, YELM, (0, 0, 4.15), p=e); cyl(.13, .5, bm, (0, 0, 1.4), p=e, r2=.09); box((.42, 1.9, .34), bm, (0, 0, 1.05), p=e, bev=.1)
    c = bpy.data.curves.new('ijuk', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = .013; c.bevel_resolution = 1
    for i in range(520):
        x, y = rnd.uniform(-.17, .17), rnd.uniform(-.9, .9); s = c.splines.new('POLY'); s.points.add(3)
        for q, k in zip(s.points, (0, .4, .75, 1)): q.co = (x * (1 + .9 * k) + .10 * k * k + rnd.uniform(-.02, .02), y * (1 + .18 * k) + rnd.uniform(-.02, .02), .92 * (1 - k) + .02, 1)
    c.materials.append(mat('ijuk', (.95, .42, .05), .6)); o = bpy.data.objects.new('ijuk', c); col.objects.link(o); o.parent = e; reg(o); return e
BRA = broom('A')

# ---- B: disapu dari dekat
BRB = broom('B'); grup('B')
BIG = sph(1, HG, seg=48); FR = []
for i in range(70):
    r = rnd.uniform(.045, .13) if i < 26 else rnd.uniform(.025, .055); an = rnd.uniform(math.radians(105), math.radians(255)); d = rnd.uniform(.3, 2.0)
    x, y = .1 + math.cos(an) * d, math.sin(an) * d * .85
    if i % 3 == 0:      # masuk ke celah nat
        if i % 2: x = round(x)
        else: y = round(y)
        r = min(r, .055); z = -.03
    else: z = 0
    FR.append((sph(1, HG, seg=20), x, y, z, r, 0 if i < 26 else 1, rnd.randrange(26)))

# ---- C: maskot raksa
HGM = metal('raksawajah', (.95, .96, 1), .30)
MC, EY = mascot('C', HGM); CB = [(sph(1, HG), x, y, r) for x, y, r in [(-1.7, .5, .22), (1.65, .2, .28), (1.25, -1.0, .13), (-1.35, -.9, .16), (-2.0, 1.8, .15), (2.1, 1.7, .2), (.4, -1.5, .08), (-.5, -1.7, .06)]]

# ---- D1 vacuum
grup('D1'); VC = empty(); box((1.0, 2.5, .42), RED, (0, 0, .28), p=VC, bev=.16); box((.12, 2.3, .16), GRILL, (-.50, 0, .12), p=VC, bev=.03); box((.5, .9, .1), GRILL, (.05, 0, .50), p=VC, bev=.04)
tube_o = tube('selang', [(.2, 0, .45), (.7, 0, .95), (1.7, 0, 1.9), (3.4, 0, 3.6)], [.2, .17, .16, .16], GRILL, VC); reg(tube_o)
VB = [(sph(1, HG, seg=24), rnd.uniform(-1.7, -.3), rnd.uniform(-1.1, 1.1), rnd.uniform(.05, .17)) for _ in range(26)]

# ---- D2 wastafel
grup('D2'); CER = mat('keramik', (.80, .20, .30), .5)
lathe([(4.2, .95), (2.35, .95), (2.2, .88), (2.05, .6), (1.7, .18), (1.0, -.12), (.42, -.22), (.36, -.3)], CER); lathe([(.46, -.19), (.40, -.17), (.33, -.22), (.33, -.7)], STEEL); cyl(.36, .02, BLACK, (0, 0, -.55))
tube_o = tube('keran', [(0, 2.6, .9), (0, 2.6, 2.2), (0, 2.2, 2.75), (0, 1.3, 2.7), (0, 1.0, 2.25)], [.2, .18, .17, .16, .17], STEEL); reg(tube_o)
SB = [(sph(1, HG, seg=24), rnd.uniform(0, 6.28), rnd.uniform(.9, 1.9), rnd.uniform(.06, .16), rnd.uniform(0, 1)) for _ in range(20)]
def bowl(r): return -.22 + .40 * max(0, (r - .42) / 1.28)**1.5 if r > .42 else -.25 - (.42 - r) * 1.2

# ---- E1 jendela
grup('E1'); WALL = mat('tembok', (.80, .62, .36), .9, bump=.1, scale=8, var=(.84, .66, .40)); WOOD = mat('kayu', (.42, .19, .07), .5, bump=.2, scale=6, var=(.50, .25, .10)); SKY = mat('langit', (.10, .42, 1), .9, emit=.75)
WY = 4.6
box((10, .3, 14), WALL, (-6.7, WY, 3), bev=0); box((10, .3, 14), WALL, (6.7, WY, 3), bev=0); box((3.4, .3, 3.0), WALL, (0, WY, .3), bev=0); box((3.4, .3, 6), WALL, (0, WY, 8.2), bev=0)
box((14, .1, 12), SKY, (0, WY + 6, 4), bev=0)
for x, z, r in [(-1.4, 5.0, .45), (-.9, 5.2, .55), (-.4, 5.0, .4), (1.0, 4.0, .35), (1.4, 4.15, .45)]: sph(r, mat('awan', (1, 1, 1), .9, emit=1.6), (x, WY + 5, z), (1.2, .3, .8))
for x in (-1.72, 1.72): box((.18, .5, 3.7), WOOD, (x, WY - .05, 3.5))
for z in (1.75, 5.25): box((3.9, .55, .2), WOOD, (0, WY - .08, z))
LF = []
for q in (-1, 1):
    h = empty(); h.location = (q * 1.62, WY - .15, 3.5)
    for x in (0.07, 1.5): box((.14, .1, 3.2), WOOD, (-q * x, 0, 0), p=h)
    for z in (-1.53, 0, 1.53): box((1.55, .1, .14), WOOD, (-q * .78, 0, z), p=h)
    box((1.4, .02, 3.0), GLASS, (-q * .78, 0, 0), p=h, bev=0); LF.append((h, q))
CT = []
for q in (-1, 1):
    n = 40; nz = 14; v = [(q * (1.75 + 1.0 * i / n), WY - .5 + .10 * math.sin(i * 1.1), 5.6 - 4.4 * j / nz) for j in range(nz + 1) for i in range(n + 1)]
    o = reg(mesh('tirai', v, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(nz) for i in range(n)], mat('tirai', (.85, .16, .22), .85))); CT.append((o, [Vector(p) for p in v], q))
cyl(.06, 6.4, STEEL, (0, WY - .45, 5.68), (0, PIH, 0))
EB = [(sph(1, HG, seg=24), x, y, r) for x, y, r in [(0, 0, .26), (.6, -.4, .15), (-.7, .3, .18), (-.3, -.7, .1), (.9, .5, .12), (-1.2, -.4, .09), (.3, .9, .1)]]

# ---- E2 tangan + karton
HN = tangan('E2', GLOVE, SHIRT)
KP = empty(); box((1.5, 1.9, .05), CARD, (-.45, 0, 0), p=KP, bev=.01); K2 = box((1.7, 2.3, .05), CARD, (-1.75, .1, .06), (0, math.radians(-2), math.radians(4)), bev=.01)
HB = [(sph(1, HG, seg=28), rnd.uniform(-.75, 1.0), rnd.uniform(-.75, .75), r) for r in [.21, .15, .17, .12, .10, .13, .08, .07, .09, .06, .06, .05, .08, .1]]

# ---- F toples
grup('F'); JR = empty(); lathe([(0, .02), (1.05, .02), (1.15, .12), (1.15, 1.95), (1.05, 2.2), (.88, 2.3), (.88, 2.62)], JGL, JR); lathe([(0, .08), (1.0, .08), (1.08, .16), (1.08, .30), (1.0, .36), (0, .37)], HG, JR)
LD = empty(); cyl(1.0, .42, RED, (0, 0, 0), p=LD, v=48)
for i in range(36): box((.05, .06, .36), RED, (math.cos(i * .1745) * 1.0, math.sin(i * .1745) * 1.0, 0), (0, 0, i * .1745), LD, .01)
FM, FE = mascot('F', HGM, .72); FM.location = (0, -.12, .34)
def decal(s, size, z, m, y=-1.19):
    c = bpy.data.curves.new('t', 'FONT'); c.body = s; c.size = size; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.font = FNT; c.extrude = .004; c.materials.append(m); o = bpy.data.objects.new('t', c); col.objects.link(o); o.location = (0, y, z); o.rotation_euler = (PIH, 0, 0); return reg(o)
FNT = bpy.data.fonts.load(os.path.join(HERE, 'font/ps2p.ttf'))
box((1.55, .03, .50), YELM, (0, -1.17, 1.83), bev=.03); decal('LIMBAH B3', .165, 1.92, BLACK); decal('RAKSA', .14, 1.73, BLACK)
def shotname(t): return 'A' if t < 4.8 else 'B' if t < 9.9 else 'C' if t < 16.05 else 'D1' if t < 17.93 else 'D2' if t < 19.8 else 'E1' if t < 21.68 else 'E2' if t < 24.0 else 'F'
def pose(t, g):
    if g == 'A':
        hit = .5; k = min(1, t / hit); a = max(0, t - hit)
        TH.location = (0, 0, lerp(2.7, .13, k * k)); TH.rotation_euler = (0, lerp(-1.5, 0, k), lerp(1.2, .45, k))
        q = eo(t, hit, hit + .9); hop = .35 * math.sin(math.pi * min(1, a / .32)) if a else 0
        PA.location = (-.42 * q, -.10 * q, hop); PA.rotation_euler = (0, 0, -.55 * q); PB.location = (.38 * q, .22 * q, hop * .8); PB.rotation_euler = (0, 0, .35 * q)
        for o, an, d, r in SH: u = d * eo(t, hit, hit + .8); o.hide_render = a <= 0; o.location = (math.cos(an) * u, math.sin(an) * u, .02 + .7 * math.sin(math.pi * min(1, a / .5)) * d * .5); o.rotation_euler = (r * (1 - min(1, a / .5)), 0, an)
        for o, an, d, r in BA: u = d * eo(t, hit, hit + 1.7); o.hide_render = a <= 0; bead(o, -.25 + math.cos(an) * u, -.25 + math.sin(an) * u * 1.25, r, .8 * math.sin(math.pi * min(1, a / .4)) * d * .45)
        e = ease(t, 1.7, 2.5); BRA.location = (lerp(6, 1.35, e) + (.10 * math.sin(t * 13) if t > 2.5 else 0), .9, .45 * (1 - e)); BRA.rotation_euler = (0, math.radians(14), math.radians(12))
        u = ease(t, 0, 4.8); view((lerp(-.3, .1, u), lerp(-5.4, -5.0, u), lerp(6.4, 5.6, u)), (lerp(0, .15, u), .35, .1), 39)
    elif g == 'B':
        x = lerp(3.6, .30, ease(t, 4.9, 5.77)); x = lerp(x, -.75, ease(t, 5.77, 6.3)); x = lerp(x, 1.6, ease(t, 6.5, 7.1)); x = lerp(x, -1.0, ease(t, 7.2, 7.9)); x = lerp(x, 4.2, ease(t, 8.0, 8.7))
        BRB.location = (x, .1, .25 * ease(t, 6.4, 6.7) * (1 - ease(t, 7.0, 7.3)) + .5 * ease(t, 8, 8.5)); BRB.rotation_euler = (0, math.radians(12), 0)
        BIG.hide_render = t > 5.77; bead(BIG, 0, 0, .42 + .012 * math.sin(t * 9))
        for o, fx, fy, z, r, gen, src_ in FR:
            t0 = 5.77 if gen == 0 else 7.52; k_ = eo(t, t0, t0 + (1.1 if gen == 0 else .9)); s0 = FR[src_]; ox, oy = (0, 0) if gen == 0 else (s0[1], s0[2]); o.hide_render = t < t0
            if gen == 0: ex, ey = lerp(ox, fx * .75, k_), lerp(oy, fy * .75, k_); k2 = eo(t, 7.52, 8.4); ex, ey = lerp(ex, fx, k2), lerp(ey, fy, k2); zz = z * k2; rr = lerp(r * 1.3, r, k2)
            else: ex, ey, zz, rr = lerp(ox, fx, k_), lerp(oy, fy, k_), z * k_, r
            bead(o, ex, ey, rr, zz + .25 * math.sin(math.pi * min(1, max(0, t - t0) / .3)) * (1 - z))
        u = ease(t, 8.1, 9.7); view(mix((-1.0, -4.9, 3.5), (-1.35, -2.5, 1.75), u), mix((-.15, .3, .30), (-1.0, .15, 0), u), 34)
    elif g == 'C':
        a = t - 12.3; b = ease(t, 11.2, 12.3) if a < 0 else max(0, 1 - a / .4); wob = .03 * math.sin(t * 6.7) + (.03 * math.sin(t * 60) * b if a < 0 else 0); s = 1 + .10 * b
        MC.scale = (s + wob, s + wob, s - wob); MC.rotation_euler = (0, 0, .18 * math.sin(t * 1.7)); MC.location = (0, 0, .25 * abs(math.sin((t - 9.9) * math.pi / .9375)) * (t < 11.2))
        bl = 1 if (t % 1.9) > .12 else .12; EY[0].scale.z = EY[2].scale.z = 1.15 * bl; EY[1].scale = EY[3].scale = (1 if bl == 1 else .01,) * 3
        for i, (o, x, y, r) in enumerate(CB): bead(o, x, y, r * (1 + .05 * math.sin(t * 5 + i)))
        mood(ease(t, 12.2, 12.6)); u = ease(t, 12.3, 15.8); q = ease(t, 9.9, 11.8); view((.0, lerp(lerp(-6.4, -5.6, q), -7.6, u), lerp(1.9, 2.5, u)), (0, 0, lerp(1.05, 1.75, u)), 40)
    elif g == 'D1':
        x = lerp(2.6, -1.25, ease(t, 16.05, 17.7)); VC.location = (x, 0, .012 * math.sin(t * 90)); 
        for i, (o, bx, by, r) in enumerate(VB):
            d = bx - (x - .55); k_ = min(1, max(0, 1 - d / -.5)) if d < 0 else 1
            o.hide_render = d > .1; bead(o, lerp(bx, x - .4, max(0, 1 + d / .6) if d < 0 else 1), lerp(by, by * .8, 0), r)
        view((-2.9, -4.4, 3.7), (-.2, .15, .35), 34)
    elif g == 'D2':
        for o, an, r0, r, ph in SB:
            k_ = ease(t, 17.93 + ph * .5, 19.35 + ph * .45); rr = lerp(r0, .12, k_); a = an + k_ * 5.5; o.location = (math.cos(a) * rr, math.sin(a) * rr, bowl(rr) + r * .8); o.scale = (r, r, r * .84); o.hide_render = k_ > .985
        view((0, -4.3, 4.3), (0, .45, .45), 34)
    elif g == 'E1':
        k_ = ease(t, 19.8, 20.7)
        for h, q in LF: h.rotation_euler = (0, 0, q * lerp(.05, 1.75, k_))
        for o, v0, q in CT:
            for p, v in zip(o.data.vertices, v0): d = (5.6 - v.z) / 4.4; p.co = v + Vector((-q * .30 * d * d * k_ * (1 + .4 * math.sin(t * 5)), -.55 * d * d * k_ * (1 + .3 * math.sin(t * 6 + v.x * 3)), 0))
            o.data.update()
        for o, x, y, r in EB: bead(o, x, y, r)
        KEY.data.energy = 330; view((0, lerp(-6.2, -5.6, k_), 2.7), (0, 2.2, 2.35), 32)
    elif g == 'E2':
        k_ = ease(t, 21.75, 23.4); x = lerp(1.7, -.35, k_); KP.location = (x + .62, 0, .80); KP.rotation_euler = (0, math.radians(-40), 0); HN.location = (x + .22, 0, .72); HN.rotation_euler = (0, math.radians(33), math.pi)
        for o, bx, by, r in HB:
            nx = min(bx, x - .30 - r - .05 * (by * 7 % 1)); z = .10 if nx < -.95 else .10 * ease(-nx, .75, .95); bead(o, nx, by, r, z)
        view((-1.9, -4.8, 3.7), (.0, .1, .40), 34)
    else:
        k_ = ease(t, 24.0, 25.2); LD.location = (0, 0, lerp(4.6, 2.62, k_)); LD.rotation_euler = (0, 0, -7 * k_); bl = 1 if (t % 1.7) > .12 else .12; FE[0].scale.z = FE[2].scale.z = 1.15 * bl; FE[1].scale = FE[3].scale = (1 if bl == 1 else .01,) * 3
        FM.rotation_euler = (0, 0, .25 * math.sin(t * 2.4)); FM.location.z = .32 + .07 * abs(math.sin(t * 6.7)); u = ease(t, 24, 26); view((0, lerp(-7.6, -7.2, u), 2.9), (0, 0, 1.55), 40)

jalan(pose, shotname, tanpa_lantai=('D2',))
