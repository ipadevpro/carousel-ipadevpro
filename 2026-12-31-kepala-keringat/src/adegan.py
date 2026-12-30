"""Kepala bayi basah keringat saat tidur (termoregulasi): 6 slide carousel 8-bit."""
import os, sys; sys.path.insert(0, os.environ.get('MESIN') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../template/carousel8bit'))
from dunia_c import *
import dunia; dunia.LANGIT = 'interior'
ubin((.10, .22, .36), (.04, .10, .19), (.015, .03, .07), 'kayu')
R = math.radians; UNGU, UNGU2 = (.30, .14, .72), (.78, .70, 1)
RB = mat('rb', (.10, .045, .025), .35, coat=.6); AL = mat('al', (.06, .025, .015), .8); PIPI = mat('pp', (1, .14, .18), .6, emit=.2); HDG = mat('hd', (.78, .30, .17), .5, .1); KIL = mat('kl', (1, 1, 1), .3, emit=3)
AIR = mat('air', (.01, .22, .95), .35, coat=.4, emit=.22); KAYU = mat('kayu', (.42, .17, .05), .5, coat=.2); PTH = mat('pth', (.95, .96, 1), .5); BIN = mat('bin', (1, .72, .16), .5, emit=.8); GEL = mat('gel', (.03, .05, .16), .4, coat=.4)
def tetes(p, loc, s=.2, rot=0):
    e = empty(); e.parent = p; e.location = loc; e.scale = (s,) * 3; e.rotation_euler = (0, rot, 0)
    lathe([(0, -1), (.38, -.92), (.66, -.68), (.76, -.35), (.68, 0), (.46, .42), (.22, .85), (0, 1.25)], AIR, e, 24); sph(.15, KIL, (-.30, -.66, -.30), (1, .5, 1.5), e); return e
def wajah(e, K, r, mata='tidur', mulut='senyum', u=1.):
    def on(x, z, d=0): return K + Vector((x * u, -math.sqrt(max(0, 1 - (x * u / r[0])**2 - (z * u / r[2])**2)) * r[1] - d, z * u))
    for q in (-1, 1):
        if mata == 'tidur': reg(tube('mt', [on(q * .46, .04, .03), on(q * .31, -.07, .05), on(q * .16, .04, .03)], [.042 * u] * 3, HITAM, e))
        else: sph(.15 * u, HITAM, on(q * .31, .05), (.85, .45, 1.15), e); sph(.055 * u, KIL, on(q * .31, .05) + Vector((-.045, -.075, .07)) * u, p=e)
        reg(tube('al', [on(q * .20, .34, .02), on(q * .31, .37, .02), on(q * .43, .33, .02)], [.026 * u] * 3, AL, e)); sph(.14 * u, PIPI, on(q * .52, -.20, -.02), (1, .3, .6), e)
    sph(.07 * u, HDG, on(0, -.10, .02), (1.1, .8, .8), e)
    m = {'senyum': [(-.17, -.27), (0, -.36), (.17, -.27)], 'datar': [(-.09, -.32), (0, -.34), (.09, -.32)], 'o': [(-.05, -.31), (0, -.34), (.05, -.31)]}[mulut]
    reg(tube('ml', [on(x, z, .09) for x, z in m], [.04 * u] * 3, HITAM, e)); return on
def kepala(p, mata='tidur', mulut='datar'):
    """kepala bayi muda: rambut tipis dan lepek, menghadap -Y"""
    e = empty(); e.parent = p; gabung([((0, 0, 0), (.92, .84, .84)), ((-.42, -.34, -.30), (.40, .38, .34)), ((.42, -.34, -.30), (.40, .38, .34)), ((0, -.38, -.50), (.32, .32, .22)), ((-.92, .05, -.10), (.13, .16, .19)), ((.92, .05, -.10), (.13, .16, .19))], .035, lambda v: SK, e)
    on = wajah(e, Vector((0, 0, 0)), (.93, .86, .84), mata, mulut); sph(1, RB, (0, .20, .13), (.91, .80, .80), e)
    for x0, x1, z1 in ((-.10, -.42, .50), (.02, -.14, .44), (.12, .16, .47), (.20, .44, .52)): reg(tube('hl', [(x0, -.28, .84), (x1 * .8, -.62, .70), on(x1, z1, .01)], [.085, .07, .02], RB, e))
    reg(tube('pusar', [(.02, -.10, .88), (.14, -.12, 1.04), (.0, -.14, 1.12), (-.08, -.14, 1.02)], [.07, .05, .04, .015], RB, e)); return e
def romper(v): return UNGU2 if (int((v.x + 9) / .22) + int((v.z + 9) / .22)) % 2 else UNGU
def duduk(p, w=romper):
    P = [((0, 0, .52), (.70, .58, .60)), ((0, 0, .98), (.56, .46, .32))]
    for q in (-1, 1): P += [((q * .60, -.10, .92), (.24, .24, .26)), ((q * .76, -.22, .66), (.20, .22, .30)), ((q * .68, -.50, .42), (.18, .28, .17)), ((q * .54, -.74, .38), (.16, .15, .14)), ((q * .55, -.62, .16), (.34, .52, .24)), ((q * .66, -1.10, .17), (.22, .22, .24))]
    gabung(P, .035, lambda v: SK if v.z > 1.14 and abs(v.x) < .34 or v.y < -.92 or v.y < -.60 and v.z > .30 or abs(v.x) > .62 and v.z < .80 else w(v), p)
def botol(p=None):
    """botol suplemen tetes, label bergambar tulang"""
    e = empty(); e.parent = p; lathe([(0, 0), (.44, 0), (.50, .07), (.50, .98), (.42, 1.14), (.20, 1.24), (.20, 1.34), (0, 1.34)], mat('kaca', (.55, .17, .02), .12, coat=1), e); lathe([(.505, .18), (.52, .20), (.52, .86), (.505, .88)], PTH, e)
    lathe([(0, 1.62), (.24, 1.60), (.26, 1.56), (.26, 1.30), (.22, 1.28)], PTH, e); lathe([(0, 2.12), (.10, 2.10), (.15, 2.0), (.15, 1.72), (.12, 1.60)], mat('karet', (.80, .05, .30), .5, coat=.3), e); T = mat('tul', (.06, .30, .70), .5)
    cyl(.05, .32, T, (0, -.53, .53), (0, PIH, 0), e)
    for x in (-.17, .17):
        for z in (-.06, .06): sph(.085, T, (x, -.53, .53 + z), (1, .4, 1), e)
    return e
def kipas(p=None):
    e = empty(); e.parent = p; RG = mat('rg', (.05, .62, .60), .35, coat=.5); lathe([(0, 0), (.46, 0), (.46, .08), (.16, .16), (0, .16)], RG, e); cyl(.06, .62, PTH, (0, .10, .42), p=e); K = empty(); K.parent = e; K.location = (0, -.05, 1.22)
    for r, t in ((.66, .055), (.40, .022)): bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=t, major_segments=48, location=(0, -.10, 0), rotation=(PIH, 0, 0)); o = bpy.context.object; o.data.materials.append(RG); o.data.shade_smooth(); o.parent = K; reg(o)
    for i in range(3): a = i * 2.0944 + .4; o = sph(1, mat('bl', (.80, .92, 1), .4, coat=.4), (.30 * math.cos(a), 0, .30 * math.sin(a)), (.31, .05, .17), K); o.rotation_euler = (.35, -a, 0)
    for i in range(12): a = i * math.pi / 6; reg(tube('j', [(.10 * math.cos(a), -.18, .10 * math.sin(a)), (.65 * math.cos(a), -.10, .65 * math.sin(a))], [.012] * 2, RG, K))
    sph(.13, RG, (0, -.16, 0), (1, .6, 1), K); cyl(.20, .30, RG, (0, .2, 0), (PIH, 0, 0), K); return e
def lipatan(p=None):
    e = empty(); e.parent = p
    for i, c in enumerate(((.10, .20, .62), (.85, .30, .55), (.10, .52, .40))):
        o = box((1.30 - i * .05, .95, .34), mat('sl', c, .95, bump=.4, scale=25), (0, 0, .18 + i * .35), (0, 0, (i - 1) * .06), e, .15); box((.16, .97, .35), PTH, (.34, 0, .18 + i * .35), (0, 0, (i - 1) * .06), e, .15)
    return e
def angin(pts, r=.045): reg(tube('ang', pts, [r * .4] + [r] * (len(pts) - 2) + [r * .3], mat('ang', (.60, .92, 1), .5, emit=.7)))
# 1 sampul: dilihat dari atas, bayi telentang di kasur
grup('1'); box((14, .3, 9), mat('sprei1', (.02, .30, .27), .9, bump=.3, scale=8), (0, .95, 1.5), bev=0); TT = mat('ttk', (.10, .52, .46), .9)
for i in range(-5, 6):
    for j in range(-2, 7): sph(.075, TT, (i * .62 + .31 * (j % 2), .80, j * .55), (1, .3, 1))
sph(1, mat('basah', (.008, .13, .14), .35, coat=.5), (-.62, .80, 1.98), (1.26, .06, 1.02))
T1 = empty(); T1.location = (-.62, .10, -.10); P = [((0, .10, .55), (.66, .46, .62)), ((0, .10, .98), (.52, .40, .30))]
for q in (-1, 1): P += [((q * .62, .10, 1.02), (.26, .24, .24)), ((q * .92, .08, 1.22), (.21, .20, .24)), ((q * 1.10, .06, 1.50), (.17, .17, .22)), ((q * 1.12, .04, 1.78), (.17, .16, .16)), ((q * .42, 0, -.12), (.32, .36, .40))]
gabung(P, .035, lambda v: SK if abs(v.x) > .84 or v.z > 1.18 else romper(v), T1); H1 = kepala(T1, 'tidur', 'datar'); H1.location = (0, -.10, 1.95); H1.rotation_euler = (R(4), R(-7), 0)
for x, z, s in ((-.66, 2.30, .16), (-.36, 2.18, .11), (.42, 2.20, .13), (.70, 2.34, .16)): tetes(T1, (x, -1.0 + abs(x) * .40, z), s)
for x, z, s in ((-1.22, 2.52, .19), (1.24, 2.50, .19), (1.42, 2.06, .13), (-1.46, 2.10, .13)): tetes(T1, (x, -.45, z), s)
BT = botol(); BT.location = (1.52, -.55, .62); BT.rotation_euler = (0, R(12), R(8)); BT.scale = (.88,) * 3
# 2 saraf simpatis membuka keran keringat
dinding('2', (.26, .05, .42), 'keramik', 3.2); N2 = empty(); N2.location = (-1.05, 0, 1.42); KN = (1, .62, .05)
gabung([((0, 0, 0), (.78, .68, .74))] + [(Vector((math.cos(R(a)) * r, .05, math.sin(R(a)) * r)), (s, s, s)) for a, L in ((125, 1.22), (68, 1.20), (172, 1.24), (222, 1.28)) for r, s in ((.72, .27), (.88, .20), (1.03, .15), (L, .13))] + [((-.30, 0, -.80), (.17, .17, .30)), ((.30, 0, -.80), (.17, .17, .30)), ((-.34, -.12, -1.10), (.24, .30, .15)), ((.34, -.12, -1.10), (.24, .30, .15))], .035, lambda v: mix(KN, (1, .30, .04), min(1, max(0, (v.length - .75) * 1.6))), N2, 3)
wajah(N2, Vector((0, 0, .02)), (.79, .69, .75), 'buka', 'senyum', .95); K2 = metal('krom', (.70, .78, .92), .22); KM = mat('puter', (.90, .05, .14), .35, coat=.6)
cyl(.34, .12, K2, (1.35, .9, 2.0), (PIH, 0, 0)); cyl(.17, 1.4, K2, (1.35, .2, 2.0), (PIH, 0, 0)); sph(.29, K2, (1.35, -.35, 2.0)); reg(tube('leher', [(1.35, -.35, 2.0), (1.35, -.95, 2.02), (1.35, -1.05, 1.80), (1.35, -1.05, 1.60)], [.18, .18, .17, .19], K2)); cyl(.07, .34, K2, (1.35, -.35, 2.36))
for a in (0, 90): o = cyl(.075, .95, KM, (1.35, -.35, 2.53), (0, PIH, R(a + 20)))
sph(.14, KM, (1.35, -.35, 2.56)); reg(tube('akson', [(-.42, -.25, 1.40), (.10, -.65, 1.40), (.42, -.75, 2.0), (.78, -.60, 2.46)], [.15, .11, .10, .10], mat('aks', KN, .5))); sph(.17, mat('aks', KN, .5), (.88, -.55, 2.50))
for x, z, s in ((1.35, 1.22, .20), (1.24, .74, .17), (1.50, .82, .14), (1.40, .38, .18)): tetes(None, (x, -1.08, z), s)
# 3 yang dihindari
dinding('3', (.42, .10, .03)); ALAS = mat('alas', (.04, .10, .30), .5); TEPI = mat('tepi', (.10, .60, .85), .4)
for i, (f, s) in enumerate(((botol, .80), (kipas, .92), (lipatan, .92))):
    x = (i - 1) * 1.66; box((1.40, 1.25, .70), ALAS, (x, 0, .35), bev=.05); box((1.48, 1.33, .12), TEPI, (x, 0, .72), bev=.03); o = f(); o.location = (x, 0, .79); o.scale = (s,) * 3
# 4 kamar sejuk
dinding('4', (.05, .30, .14)); W, H_, X4, Z4 = 1.75, 1.45, 1.42, 2.36; box((W, .1, H_), mat('malam', (.02, .06, .26), .5, emit=.7), (X4, 4.45, Z4), bev=0); KS = mat('kusen', (.85, .88, .95), .6); sph(.22, BIN, (X4 + .35, 4.3, Z4 + .30), (1, .2, 1))
for a, b, c, d in ((0, H_ / 2, W + .2, .14), (0, -H_ / 2, W + .3, .16), (-W / 2, 0, .14, H_), (W / 2, 0, .14, H_)): box((c, .25, d), KS, (X4 + a, 4.32, Z4 + b), bev=.02)
box((.80, .08, H_), mat('daun', (.45, .75, .95), .2, coat=1), (X4 + W / 2 + .30, 4.0, Z4), (0, 0, R(-40)), bev=.03)
B4 = empty(); B4.location = (-.15, 0, 0); box((4.1, 1.9, .26), mat('kasur', (.86, .90, 1), .85), (0, 0, .98), p=B4, bev=.11); box((4.2, 2.0, .12), KS, (0, 0, .80), p=B4, bev=.03)
for x in (-2.12, 2.12): box((.18, .18, 1.75), KS, (x, -.95, .87), p=B4, bev=.05); box((.18, .18, 1.75), KS, (x, .95, .87), p=B4, bev=.05); box((.14, 1.9, .14), KS, (x, 0, 1.62), p=B4, bev=.04); [box((.09, .09, .7), KS, (x, y, 1.28), p=B4, bev=.02) for y in (-.5, 0, .5)]
for i in range(9): box((.10, .10, .72), KS, (-1.72 + i * .43, -.97, .40), p=B4, bev=.02)
T4 = empty(); T4.parent = B4; T4.location = (.10, -.20, 1.08); T4.scale = (.84,) * 3; H4 = kepala(T4, 'tidur', 'senyum'); H4.location = (-1.05, -.10, .74); H4.rotation_euler = (R(-6), R(-40), R(6))
P = [((-.05, 0, .40), (.56, .50, .42)), ((.42, 0, .42), (.62, .54, .44)), ((-.02, -.40, .66), (.20, .20, .20)), ((.06, -.46, .86), (.16, .16, .20)), ((.12, -.48, 1.04), (.15, .15, .14)), ((1.00, -.26, .52), (.36, .25, .28)), ((1.26, -.28, .74), (.25, .22, .24)), ((1.48, -.28, .52), (.20, .19, .26)), ((1.60, -.30, .26), (.24, .17, .15)), ((1.02, .24, .56), (.36, .25, .30)), ((1.34, .24, .90), (.24, .21, .26))]
gabung(P, .035, lambda v: SK if v.x > 1.12 or v.z > .78 else romper(v), T4)
for k, (z, x0) in enumerate(((2.62, .55), (2.28, .20), (1.96, .75))): angin([(x0, 1.5, z), (x0 - .35, 1.4, z + .10), (x0 - .70, 1.3, z - .08), (x0 - 1.05, 1.2, z + .06)], .05)
# 5 ditimbang dan diperiksa
dinding('5', (.04, .16, .42), 'keramik', 3.6); TB = mat('timb', (.92, .94, 1), .4, coat=.4); TK = mat('timb2', (.90, .08, .32), .4, coat=.5); box((1.9, 1.2, .95), TK, (0, .2, .50), bev=.16); cyl(.46, .10, TB, (0, -.42, .55), (PIH, 0, 0), v=56); cyl(.10, .3, KS, (0, .2, 1.05))
for i in range(-4, 5): a = i * .55; box((.05, .04, .11), HITAM, (.37 * math.sin(a), -.48, .55 + .37 * math.cos(a)), (0, a, 0), bev=0)
reg(tube('jr', [(0, -.50, .55), (.17, -.50, .82)], [.045, .03], KM)); sph(.06, HITAM, (0, -.50, .55)); box((3.0, 1.5, .13), TB, (0, .1, 1.14), bev=.05)
for x in (-1.5, 1.5): box((.13, 1.5, .34), TB, (x, .1, 1.27), (0, R(18 if x > 0 else -18), 0), bev=.05)
T5 = empty(); T5.location = (0, .15, 1.20); T5.scale = (.66,) * 3; duduk(T5); H5 = kepala(T5, 'buka', 'datar'); H5.location = (0, -.10, 1.76)
BK = empty(); BK.location = (-1.85, -.1, 1.05); BK.rotation_euler = (R(-8), R(-6), R(14)); BK.scale = (.9,) * 3; box((.95, .10, 1.25), mat('kia', (1, .35, .55), .6), (0, 0, .2), p=BK, bev=.03); hati(0, .30, .20, PTH, -.09).parent = BK; box((.60, .03, .08), PTH, (0, -.06, -.12), p=BK, bev=0); box((.45, .03, .08), PTH, (0, -.06, -.27), p=BK, bev=0); cyl(.05, 1.0, KS, (-1.85, .1, .1))
ST = mat('stet', (.03, .05, .12), .4, coat=.6); reg(tube('st', [(1.62, -.3, 2.55), (1.45, -.45, 2.05), (1.72, -.5, 1.72), (2.0, -.45, 2.05), (1.85, -.3, 2.55)], [.055] * 5, ST)); reg(tube('st', [(1.72, -.5, 1.76), (1.72, -.55, 1.30), (1.95, -.60, 1.0)], [.055] * 3, ST)); cyl(.21, .12, metal('stm', (.8, .85, .95), .25), (1.98, -.62, .92), (PIH, 0, 0))
# 6 ibu dan bayi beristirahat
grup('6'); box((40, .1, 24), mat('langit6', (.22, .06, .34), .95, emit=.5), (0, 6, 6), bev=0); M6 = empty(); M6.location = (-.50, .15, 0); HJ, HJ2 = (.02, .46, .50), (.01, .26, .32)
gabung([((0, .30, 1.98), (1.06, .86, 1.06)), ((0, .12, 1.02), (.78, .62, .42)), ((0, .15, .55), (1.25, .72, .62)), ((0, .15, -.1), (1.55, .80, .8)), ((-.35, -.20, .92), (.52, .42, .30)), ((.35, -.20, .92), (.52, .42, .30))], .04, lambda v: mix(HJ, HJ2, .5 + .5 * math.sin(v.x * 9 + v.z * 5) if v.z < 1.25 else 0), M6)
KM6 = empty(); KM6.parent = M6; KM6.location = (0, -.22, 1.92); KM6.rotation_euler = (0, R(9), R(6)); gabung([((0, 0, 0), (.80, .62, .82)), ((0, -.10, -.50), (.42, .44, .28))], .035, lambda v: SK, KM6); wajah(KM6, Vector((0, 0, 0)), (.80, .64, .82), 'tidur', 'senyum', .95)
T6 = empty(); T6.location = (.98, -.72, .05); T6.scale = (.74,) * 3; H6 = kepala(T6, 'tidur', 'senyum'); H6.location = (0, 0, 1.72); H6.rotation_euler = (R(-4), R(-20), R(-6)); gabung([((.05, .1, .62), (.82, .66, .72)), ((.05, .1, -.1), (.86, .70, .7)), ((-.35, -.25, .92), (.45, .40, .26)), ((.38, -.25, .88), (.42, .40, .26))], .04, romper, T6)
gabung([((.35, -.45, .25), (.42, .36, .34)), ((.75, -1.05, .30), (.34, .30, .27)), ((1.25, -1.35, .42), (.28, .26, .23)), ((1.62, -1.36, .55), (.20, .20, .17))], .035, lambda v: SK if v.x > 1.36 else HJ, None)
sph(.62, BIN, (-2.75, 5, 3.0), (1, .25, 1))
for x, z, s in ((1.5, 3.5, .20), (3.1, 3.1, .15), (2.5, 2.2, .12), (-3.2, 1.7, .14)): bintang(x, 5, z, s, BIN)
def pose(g):
    FIL.data.energy = 220; FIL.data.color = (1, .88, .78)
    if g == '1': view((0, -9.6, 1.5), (0, 0, 1.33), 56); return {'botol': BT.matrix_world @ Vector((0, -.4, .85))}
    if g == '2': view((0, -9.6, 1.9), (.0, 0, 1.30), 56); return {}
    if g == '3': view((0, -9.0, 2.6), (0, 0, 1.22), 47); return {f'b{i}': Vector(((i - 1) * 1.66, -.4, (1.55, 1.85, 1.25)[i])) for i in range(3)}
    if g == '4': view((0, -9.8, 2.4), (0, 0, 1.38), 54); return {}
    if g == '5': view((0, -9.6, 2.1), (0, 0, 1.40), 55); return {}
    if g == '6': view((0, -9.6, 1.8), (.05, 0, 1.50), 56); return {}
potret(pose, tanpa_lantai=('1', '6'))
