"""Balita membenturkan kepala ke bantal sebelum tidur (gerakan ritmis tidur): 6 slide carousel 8-bit."""
import os, sys; sys.path.insert(0, os.environ.get('MESIN') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../template/carousel8bit'))
from dunia_c import *
import dunia; dunia.LANGIT = 'night'
ubin((.16, .10, .34), (.07, .04, .18), (.03, .02, .08), 'kayu')
R = math.radians; BAJU, BAJU2 = (.05, .42, .24), (.55, .88, .62)
RB = mat('rambut2', (.05, .022, .016), .6); AL = mat('alis2', (.05, .02, .015), .8); PIPI = mat('pipi2', (1, .14, .18), .6, emit=.2); HDG = mat('hidung2', (.78, .30, .17), .5, .1); KIL = mat('kil', (1, 1, 1), .3, emit=3)
SPR = mat('sprei', (.62, .72, .95), .85); BTL = mat('bantal', (.95, .93, .86), .8); KUN = mat('kuning', (1, .66, .08), .45, emit=.6); KAYU = mat('kayu', (.42, .17, .05), .5, coat=.2)
def kepala(p, mata='tidur', mulut='datar'):
    """kepala balita, wajah menghadap -Y, pusat di (0,0,0)"""
    e = empty(); e.parent = p
    gabung([((0, 0, 0), (.86, .82, .80)), ((-.40, -.34, -.28), (.36, .36, .32)), ((.40, -.34, -.28), (.36, .36, .32)), ((0, -.38, -.48), (.32, .32, .22)), ((-.86, .05, -.08), (.13, .16, .20)), ((.86, .05, -.08), (.13, .16, .20))], .035, lambda v: SK, e)
    def on(x, z, d=0): return Vector((x, -math.sqrt(max(0, 1 - (x / .87)**2 - (z / .82)**2)) * .84 - d, z))
    for q in (-1, 1):
        if mata == 'tidur': reg(tube('mt', [on(q * .46, .04, .03), on(q * .31, -.07, .05), on(q * .16, .04, .03)], [.042] * 3, HITAM, e))
        else: sph(.15, HITAM, on(q * .31, .06), (.85, .45, 1.15), e); sph(.055, KIL, on(q * .31, .06) + Vector((-.045, -.075, .07)), p=e)
        reg(tube('al', [on(q * .18, .32 + (.08 if mata != 'tidur' else 0), .02), on(q * .31, .36, .02), on(q * .45, .31 - (.05 if mata != 'tidur' else 0), .02)], [.028] * 3, AL, e)); sph(.14, PIPI, (q * .53, -.66, -.22), (1, .3, .6), e)
    sph(.075, HDG, on(0, -.10, .02), (1.1, .8, .8), e)
    m = {'senyum': [(-.18, -.27), (0, -.37), (.18, -.27)], 'datar': [(-.10, -.32), (0, -.35), (.10, -.32)], 'sedih': [(-.15, -.40), (0, -.31), (.15, -.40)]}[mulut]
    reg(tube('ml', [on(x, z, .09) for x, z in m], [.04] * 3, HITAM, e))
    sph(1, RB, (0, .13, .13), (.89, .83, .80), e)
    for x, s in ((-.34, .20), (-.10, .24), (.16, .22), (.40, .17)): sph(s, RB, (x, -.56 - .05 * (abs(x) < .2), .56), (1.15, .75, .85), e)      # poni
    for q in (-.10, .10): reg(tube('jb', [(q, 0, .84), (q * 1.8, -.02, 1.02), (q * 4, -.05, 1.08)], [.07, .05, .012], RB, e))
    return e
def piyama(v): return BAJU2 if int((v.x + 9) / .20) % 2 else BAJU
def merangkak(p):
    """bertumpu lutut dan tangan, menghadap +X; kepala dipasang terpisah"""
    P = [((-1.05, 0, .86), (.62, .58, .56)), ((-.55, 0, .98), (.62, .54, .50)), ((-.05, 0, 1.02), (.52, .50, .46))]
    for y in (-.36, .36):
        P += [((-1.05, y, .48), (.30, .28, .42)), ((-1.0, y, .20), (.30, .24, .22)), ((-1.45, y, .16), (.42, .20, .17)), ((-1.95, y, .17), (.20, .17, .15)), ((.05, y, .62), (.22, .21, .42)), ((.12, y, .30), (.18, .17, .30)), ((.24, y, .09), (.22, .17, .10))]
    gabung(P, .035, lambda v: SK if v.x < -1.78 or v.x > -.2 and v.z < .22 else piyama(v), p)
def duduk(p):
    P = [((0, 0, .52), (.68, .56, .60)), ((0, 0, .98), (.56, .46, .34))]
    for q in (-1, 1): P += [((q * .60, -.10, .92), (.24, .24, .26)), ((q * .74, -.22, .66), (.20, .22, .30)), ((q * .66, -.50, .42), (.18, .28, .17)), ((q * .52, -.74, .38), (.16, .15, .14)), ((q * .55, -.62, .16), (.34, .52, .24)), ((q * .66, -1.10, .17), (.22, .22, .24))]
    gabung(P, .035, lambda v: SK if v.z > 1.12 and abs(v.x) < .34 or v.y < -.92 or v.y < -.60 and v.z > .30 else (BAJU2 if int((v.z + 9) / .18) % 2 else BAJU), p)
def tidur(p, selimut=(.85, .55, .05)):
    """berbaring sepanjang X, kepala di kiri, berselimut"""
    h = kepala(p, 'tidur', 'senyum'); h.location = (-1.02, -.10, .72); h.rotation_euler = (R(-8), R(-36), R(6))
    b2 = mix(selimut, (1, 1, 1), .55)
    gabung([((-.05, 0, .42), (.62, .66, .46)), ((.55, 0, .42), (.72, .62, .44)), ((1.25, 0, .34), (.62, .54, .36)), ((1.75, 0, .32), (.30, .42, .36))], .04, lambda v: b2 if int((v.x + 9) / .30) % 2 else selimut, p); return h
def bantal(p, loc, rot=(0, 0, 0), s=(1, 1, 1)):
    o = gabung([((x, y, 0), (.40, .40, .20)) for x in (-.36, 0, .36) for y in (-.42, 0, .42)] + [((x, y, 0), (.17, .17, .10)) for x in (-.74, .74) for y in (-.80, .80)], .04, lambda v: (.95, .93, .86) if abs(abs(v.y) - .45) > .06 else (.30, .55, .92), p); o.location = loc; o.rotation_euler = rot; o.scale = s; return o
def toa(p=None):
    """pengeras suara; corong ke -X"""
    e = empty(); e.parent = p; PT, MR = mat('toa', (.95, .96, 1), .4, coat=.4), mat('toam', (.90, .04, .38), .35, coat=.5); h = empty(); h.parent = e; h.rotation_euler = (0, R(-90), 0)
    lathe([(0, -.55), (.20, -.55), (.24, -.50), (.24, -.12), (.20, -.08)], MR, h); lathe([(.20, -.10), (.24, .10), (.36, .42), (.60, .78)], PT, h); lathe([(.60, .74), (.68, .78), (.68, .88), (.58, .88), (.50, .72), (.20, .20), (0, .15)], MR, h)
    reg(tube('pg', [(.30, 0, -.22), (.32, 0, -.62), (.12, 0, -.66), (.06, 0, -.22)], [.07] * 4, MR, e)); return e
def gelombang(p, m, n=3, r0=.35):
    for i in range(n): a = r0 + i * .24; reg(tube('gl', [(-a * math.cos(R(t)), 0, a * math.sin(R(t))) for t in (-38, -19, 0, 19, 38)], [.045] * 5, m, p))
def lengkung(m, c, r, a, b, w=.05, y=-.6):
    q = [R(a + (b - a) * i / 8) for i in range(9)]; reg(tube('lk', [(c[0] + r * math.cos(t), y, c[1] + r * math.sin(t)) for t in q], [w * (.35 + .65 * math.sin(math.pi * (i + 1) / 10)) for i in range(9)], m))
def bulan(x, y, z, r, m): sph(r, m, (x, y, z), (1, .25, 1))
BIN = mat('bintang', (1, .66, .10), .5, emit=.8); BLN = mat('bulan', (1, .80, .36), .6, emit=.7)
def jendela(x, z, w=1.5, h=1.5):
    box((w, .1, h), mat('malam', (.02, .05, .20), .5, emit=.6), (x, 4.45, z), bev=0); K = mat('kusen', (.70, .72, .85), .6)
    for a, b, c, d in ((0, h / 2, w + .2, .14), (0, -h / 2, w + .2, .14), (-w / 2, 0, .14, h), (w / 2, 0, .14, h), (0, 0, .09, h), (0, 0, w, .09)): box((c, .2, d), K, (x + a, 4.36, z + b), bev=.02)
# 1 sampul
dinding('1', (.05, .10, .34)); bintang(3.0, 4.3, 2.9, .17, BIN)
box((7, 2.6, .8), SPR, (0, .2, -.40), bev=.16); box((.24, 2.7, 2.6), KAYU, (2.35, .2, .5), bev=.08)
T1 = empty(); T1.location = (-.05, 0, 0); merangkak(T1); H1 = kepala(T1, 'tidur', 'datar'); H1.location = (.62, -.12, 1.30); H1.rotation_euler = (0, R(28), R(30)); bantal(None, (1.72, .05, .92), (0, R(-72), 0), (1.15, 1.0, 1.5))
KT = toa(); KT.location = (-1.52, -.9, 2.10); KT.rotation_euler = (0, R(10), R(205)); KT.scale = (.80,) * 3
for t in (62, 88, 114): c, d = math.cos(R(t)), math.sin(R(t)); reg(tube('bn', [(1.42 + .30 * c, -1.0, 1.75 + .30 * d), (1.42 + .62 * c, -1.0, 1.75 + .62 * d)], [.05, .03], KUN))
# 2 otak di ayunan
grup('2'); box((40, .1, 24), mat('langit2', (.025, .03, .16), .95, emit=.5), (0, 6, 6), bev=0); A2 = empty(); A2.location = (-.45, 0, 5.2); A2.rotation_euler = (0, R(-11), 0)
def otakw(v):
    n = noise.noise(Vector((v.x * 2.3, v.y * 2.3, v.z * 2.9)) + Vector((3, 1, 7))); k = max(0, 1 - abs(n) / .085); return mix((.95, .24, .42), (.42, .04, .20), min(1, k * 1.3))
O2 = empty(); O2.parent = A2; O2.location = (0, 0, -3.75)
gabung([((-.40, 0, .12), (.72, .72, .70)), ((.40, 0, .12), (.72, .72, .70)), ((0, .1, .30), (.66, .70, .62)), ((-.72, .05, -.12), (.42, .55, .42)), ((.72, .05, -.12), (.42, .55, .42)), ((0, -.15, -.28), (.74, .56, .40))], .035, otakw, O2, 2)
for q in (-1, 1):
    reg(tube('mo', [(q * .52, -.80, .02), (q * .34, -.86, -.12), (q * .16, -.86, .02)], [.055] * 3, HITAM, O2)); sph(.15, PIPI, (q * .62, -.66, -.25), (1, .4, .6), O2)
    reg(tube('tali', [(q * 1.32, 0, 6), (q * 1.32, 0, -4.62)], [.055, .055], mat('tali', (.85, .62, .25), .8), A2)); reg(tube('lg', [(q * .95, -.10, -.15), (q * 1.22, -.25, -.22), (q * 1.32, -.08, .12)], [.11, .10, .12], mat('lgn', (.95, .24, .42), .5), O2)); reg(tube('kk', [(q * .35, -.35, -.58), (q * .38, -.85, -.62), (q * .38, -.98, -.98)], [.12, .11, .12], mat('kk', (.95, .24, .42), .5), O2)); sph(.18, mat('spt', (.05, .55, .75), .4, coat=.5), (q * .38, -1.08, -1.05), (1, 1.25, .8), O2)
reg(tube('mo', [(-.16, -.80, -.24), (0, -.84, -.34), (.16, -.80, -.24)], [.05] * 3, HITAM, O2)); box((2.9, .8, .15), KAYU, (0, 0, -4.52), p=A2, bev=.04)
bulan(-2.65, 5, 2.75, .50, BLN)
for x, z, s in ((3.25, 2.75, .20), (-3.0, 1.3, .15), (2.8, 1.8, .16), (1.4, 3.95, .12), (-.9, 4.0, .12)): bintang(x, 5, z, s, BIN)
lengkung(mat('ayun', (.35, .85, 1), .5, emit=.8), (0, 5.2), 5.15, 286, 297, .06, -.3); lengkung(mat('ayun', (.35, .85, 1), .5, emit=.8), (0, 5.2), 5.15, 254, 243, .06, -.3)
# 3 terjaga
dinding('3', (.26, .03, .16)); box((7, 2.6, .8), SPR, (0, .2, -.40), bev=.16); T3 = empty(); T3.location = (-.95, 0, 0); duduk(T3); H3 = kepala(T3, 'buka', 'sedih'); H3.location = (0, -.10, 1.78); H3.rotation_euler = (0, 0, R(12)); bantal(None, (-1.0, 1.05, .75), (0, R(90), R(90)), (1.15, 1.2, 1.2))
W3 = empty(); W3.location = (1.18, -.25, 1.02); W3.rotation_euler = (0, 0, R(-10)); JM = mat('jam', (.02, .50, .62), .3, coat=.7); cyl(.80, .42, JM, (0, 0, 0), (PIH, 0, 0), W3, v=56); cyl(.66, .06, mat('muka', (.95, .94, .86), .5), (0, -.22, 0), (PIH, 0, 0), W3, v=56)
for i in range(12): a = i * math.pi / 6; box((.05, .04, .12 if i % 3 else .18), HITAM, (.54 * math.sin(a), -.26, .54 * math.cos(a)), (0, a, 0), W3, 0)
reg(tube('jr', [(0, -.29, 0), (-.17, -.29, .28)], [.05, .04], HITAM, W3)); reg(tube('jr', [(0, -.31, 0), (0, -.31, .46)], [.04, .03], mat('jr', (.90, .05, .10), .4), W3)); sph(.07, HITAM, (0, -.31, 0), p=W3)
for q in (-1, 1): sph(.30, mat('bel', (1, .62, .08), .3, coat=.6), (q * .50, 0, .82), (1, .9, .72), W3).rotation_euler = (0, q * R(32), 0); reg(tube('kj', [(q * .45, 0, -.62), (q * .62, 0, -.98)], [.10, .08], JM, W3))
sph(.10, KAYU, (0, 0, 1.02), p=W3); reg(tube('pk', [(0, 0, .76), (0, 0, 1.0)], [.04, .04], KAYU, W3))
for q in (-1, 1): lengkung(KUN, (1.18, 1.75), 1.0, 90 - q * 38, 90 - q * 62, .05, -.4)
# 4 ranjang aman
dinding('4', (.03, .24, .30)); jendela(1.55, 2.72, 1.7, 1.1); sph(.22, BLN, (1.15, 4.3, 2.50), (1, .2, 1)); B4 = empty(); B4.location = (0, 0, 0)
box((4.0, 2.0, .34), KAYU, (0, 0, .62), p=B4, bev=.07); box((3.8, 1.9, .34), SPR, (0, 0, .92), p=B4, bev=.12)
for x, h in ((-2.0, 1.85), (2.0, 1.35)):
    box((.20, 2.1, h), KAYU, (x, 0, h / 2), p=B4, bev=.08); box((.34, 2.3, h * .52), mat('empuk', (.06, .22, .62), .85), (x * .955, 0, h - h * .22), p=B4, bev=.14)
T4 = empty(); T4.parent = B4; T4.location = (-.05, -.15, 1.06); T4.scale = (.86,) * 3; tidur(T4, (.32, .10, .72)); bantal(T4, (-1.22, 0, .20), (0, R(-8), 0), (.95, 1.05, 1.1))
# 5 periksa
dinding('5', (.10, .05, .32), 'keramik', 3.4); T5 = empty(); T5.location = (-1.0, .1, 0); duduk(T5); H5 = kepala(T5, 'buka', 'datar'); H5.location = (0, -.10, 1.78); H5.rotation_euler = (0, 0, R(14))
Q5 = empty(); Q5.location = (1.18, -.10, 0); Q5.scale = (.95,) * 3; TAS = mat('tas', (.02, .42, .50), .45, coat=.4); PTH = mat('pth', (.95, .96, 1), .5); box((1.75, .85, 1.15), TAS, (0, 0, .62), p=Q5, bev=.16); box((1.80, .90, .10), mat('tas2', (.01, .20, .26), .5), (0, 0, .92), p=Q5, bev=.03); box((.62, .06, .20), PTH, (0, -.46, .52), p=Q5, bev=.02); box((.20, .07, .62), PTH, (0, -.462, .52), p=Q5, bev=.02)
reg(tube('gg', [(-.42, 0, 1.15), (-.40, 0, 1.52), (.40, 0, 1.52), (.42, 0, 1.15)], [.08] * 4, mat('tas2', (.01, .20, .26), .5), Q5)); ST = mat('stet', (.95, .35, .55), .4, coat=.5)
reg(tube('st', [(-.40, -.42, 1.22), (-.38, -.62, .98), (0, -.74, .72), (.38, -.62, .98), (.40, -.42, 1.22)], [.055] * 5, ST, T5)); reg(tube('st', [(0, -.70, .78), (.04, -.74, .52)], [.055] * 2, ST, T5)); cyl(.17, .12, metal('stm', (.8, .85, .95), .25), (.04, -.78, .46), (PIH, 0, 0), T5)
# 6 tidur di bulan sabit
grup('6'); box((40, .1, 24), mat('langit6', (.06, .05, .30), .95, emit=.55), (0, 6, 6), bev=0); n = 40; V6 = []
for y in (-.42, .42):
    for i in range(n + 1):
        t = i / n; a = R(188 + 164 * t); V6.append((2.05 * math.cos(a), y, 2.05 * math.sin(a))); x = 2.05 * math.cos(a) * .985; V6.append((x, y, -.285 - 1.02 * math.sqrt(max(0, 1 - (x / 2.03)**2)))) 
f = []; m = 2 * (n + 1)
for i in range(n): a = 2 * i; f += [(a, a + 2, a + 3, a + 1), (m + a + 1, m + a + 3, m + a + 2, m + a), (a, m + a, m + a + 2, a + 2), (a + 1, a + 3, m + a + 3, m + a + 1)]
M6 = empty(); M6.location = (0, 0, 2.35); reg(mesh('sabit', V6, f, mat('sabit', (1, .70, .20), .6, emit=.35), False)).parent = M6
T6 = empty(); T6.location = (.0, -.05, 1.10); T6.scale = (.86,) * 3; tidur(T6, (.10, .45, .85)); bantal(T6, (-1.20, .05, .22), (0, R(-14), 0), (.85, .95, 1.0))
for x, z, s in ((-2.2, 3.2, .22), (2.3, 3.3, .24), (.6, 3.35, .14), (-2.75, 1.5, .14), (2.85, 1.7, .16)): bintang(x, 5, z, s, BIN)
awan(-2.6, 4.4, .55, .9); awan(2.7, 4.4, .75, .9)
def pose(g):
    if g in '146': FIL.data.energy = 260; FIL.data.color = (1, .86, .74)      # wajah jangan tenggelam di bayangan
    if g == '1': view((0, -9.6, 2.3), (.0, 0, 1.33), 56); return {'toa': KT.matrix_world @ Vector((-.40, 0, 0))}
    if g == '2': view((0, -9.6, 1.6), (0, 0, 1.22), 56); return {}
    if g == '3': view((0, -9.6, 2.4), (.05, 0, 1.22), 56); return {}
    if g == '4': view((0, -9.8, 2.5), (.05, 0, 1.12), 53); return {}
    if g == '5': view((0, -9.8, 2.4), (.05, 0, 1.24), 55); return {}
    if g == '6': view((0, -9.6, 1.8), (0, 0, 1.42), 56); return {}
potret(pose, tanpa_lantai=('1', '2', '3', '6'))
