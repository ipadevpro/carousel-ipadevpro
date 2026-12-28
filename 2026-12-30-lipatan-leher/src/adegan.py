"""Lipatan leher bayi: contoh lengkap adegan carousel 8-bit (6 slide)."""
import os, sys; sys.path.insert(0, os.environ.get('MESIN') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../template/carousel8bit'))
from dunia_c import *
ubin()
BIN = mat('bintang', (1, .62, .06), .5, emit=.5)
# 1 sampul
dinding('1', (.10, .09, .32)); B1 = bayi('1', 1.); B1.location = (-.40, .2, .30); B1.rotation_euler = (0, 0, .10)
P1 = bedak(); P1.location = (1.62, -.95, 2.95); P1.scale = (.85,) * 3; P1.rotation_euler = (0, math.radians(-125), 0); BD = mat('serbuk', (.92, .94, 1), .9, emit=.25)
for i in range(110):
    k = rnd.random(); sph(rnd.uniform(.02, .055) * (1 + k * .7), BD, (.52 - k * .45 + rnd.gauss(0, .06 + .24 * k), -1.25 + rnd.gauss(0, .12), 2.15 - k * 1.05 + rnd.gauss(0, .10)), seg=8)
bintang(-2.2, 4.3, 3.3, .24, BIN); bintang(2.6, 4.3, 2.5, .2, BIN); bintang(-2.7, 4.3, 2.0, .16, BIN)
# 2 dalam lipatan
grup('2'); S2 = empty(); box((20, .1, 14), mat('celah', (.22, .01, .03), .9), (0, 3.4, 0), bev=0)
def w2(v):
    k = max(0, 1 - abs(v.z - .05) / 1.0); return mix(SK, RD, min(1, max(0, k * 1.25 + noise.noise(v * 1.6) * .35)))
gabung([((0, 1.1, 2.75), (5.2, 2.6, 2.35)), ((0, 1.1, -2.45), (5.6, 2.8, 2.15))], .07, w2, S2, 2); BASAH = mat('basah', (.55, .80, 1), .05, coat=1, alpha=.75)
HJ, UG, BR = mat('hj', (.10, .62, .16), .4, coat=.4), mat('ug', (.42, .10, .72), .4, coat=.4), mat('br', (.03, .42, .75), .4, coat=.4)
for m, r, x, z, a, j in ((HJ, .52, -1.55, .12, -.12, 0), (UG, .56, -.05, .20, .0, 1), (BR, .44, 1.35, .10, .15, 0), (HJ, .27, .72, -.36, .3, 0), (UG, .30, -.82, -.34, -.1, 1), (BR, .25, -2.25, -.2, .2, 0), (UG, .30, 2.15, .05, .2, 1)): kuman(m, S2, r, (x, -1.55 - (.2 if r < .4 else 0), z), a, j)
for i in range(22): x = rnd.uniform(-2.4, 2.4); up = i % 2; z = rnd.uniform(1.0, 2.3) if up else rnd.uniform(-1.6, -.8); y = 1.1 - 2.6 * math.sqrt(max(0, 1 - (x / 5.2)**2 - ((z - 2.75) / 2.35)**2)) if up else 1.1 - 2.8 * math.sqrt(max(0, 1 - (x / 5.6)**2 - ((z + 2.45) / 2.15)**2)); sph(rnd.uniform(.06, .15), BASAH, (x, y, z), (1, .6, 1.25))
# 3 tiga barang
dinding('3', (.20, .05, .30)); ALAS = mat('alas', (.10, .07, .30), .5); TEPI = mat('tepi', (.95, .55, .05), .4)
I3 = []
for i, f in enumerate((bedak, telon, sabun)):
    x = (i - 1) * 1.72; box((1.40, 1.25, .70), ALAS, (x, 0, .35), bev=.05); box((1.48, 1.33, .12), TEPI, (x, 0, .72), bev=.03); o = f(); o.location = (x, 0, .80); o.scale = (1.05,) * 3 if i < 2 else (.95,) * 3; I3.append(o)
# 4 tepuk kering
dinding('4', (.03, .22, .34)); B4 = bayi('4', .55, angkat=1); B4.location = (-.35, .2, .30); HD = tangan('4', mat('tgn', (.72, .33, .18), .5, .1), mat('lengan', (.85, .10, .30), .8)); grup('4')
HK = mat('handuk', (.80, .90, 1), .95, bump=.5, scale=30); n = 26; v = []
for j in range(n):
    for i in range(n): a, b = i / (n - 1) - .5, j / (n - 1) - .5; v.append((a * 1.5 + .05 * math.sin(b * 9), -.10 - .35 * (1 - (2 * a)**2) + .07 * math.sin(a * 17 + b * 5), b * 1.25 - .10 * math.cos(a * 6)))
TW = reg(mesh('handuk', v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], HK)); q = TW.modifiers.new('t', 'SOLIDIFY'); q.thickness = .09
# 5 periksa
dinding('5', (.34, .02, .07)); B5 = bayi('5', 1.); B5.location = (0, .3, .30); AB = mat('stet', (.03, .05, .09), .4, coat=.5)
reg(tube('stetoskop', [(2.4, -1.2, 3.6), (2.3, -1.5, 2.3), (1.7, -1.7, 1.3), (.9, -1.5, .75), (.25, -1.12, .92)], [.07] * 5, AB)); cyl(.30, .14, metal('stm', (.8, .85, .95), .25), (.12, -.88, .98), (PIH, 0, 0)); cyl(.21, .06, mat('stb', (.05, .35, .75), .4), (.12, -.98, .98), (PIH, 0, 0))
# 6 senang
grup('6'); box((40, .1, 24), mat('langit', (.10, .42, .80), .95, emit=.35), (0, 6, 9), bev=0); B6 = bayi('6', 0., senang=True, angkat=.5); B6.location = (0, .2, .30); awan(-2.6, 5.5, 2.9, .8); awan(2.7, 5.5, 3.1, .8)
HT = mat('hati', (.95, .04, .14), .35, coat=.6, emit=.25)
for x, z, s in ((-1.60, 2.9, .30), (1.65, 2.9, .28), (1.8, 2.2, .18), (-2.1, 2.3, .20)): hati(x, z, s, HT)
def pose(g):
    if g == '1': view((0, -9.6, 2.7), (.05, 0, 2.02), 56); return {'bedak': P1.matrix_world @ Vector((0, 0, .8))}
    if g == '2': view((0, -8.2, .1), (0, 0, -.10), 44); return {}
    if g == '3': view((0, -9.0, 3.0), (0, 0, 1.18), 47); return {f'b{i}': Vector(((i - 1) * 1.72, -.4, 1.62 if i < 2 else 1.3)) for i in range(3)}
    if g == '4': HD.location = (.50, -1.30, 1.38); HD.rotation_euler = (math.radians(20), math.radians(32), math.radians(168)); TW.scale = (.85,) * 3; TW.location = (.32, -1.10, 1.12); TW.rotation_euler = (0, .12, .10); view((0, -9.6, 2.7), (.10, 0, 2.02), 56); return {}
    if g == '5': view((0, -9.6, 2.7), (.15, 0, 2.02), 56); return {}
    if g == '6': view((0, -9.6, 2.7), (0, 0, 2.00), 54); return {}
potret(pose, tanpa_lantai=('2',))
