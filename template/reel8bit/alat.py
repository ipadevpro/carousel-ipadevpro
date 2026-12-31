"""Benda bersama untuk reel personifikasi: from dunia import *; from alat import *"""
from dunia import *
KULIT = mat('kulit', (.80, .42, .25), .5, sss=.25); BAJU = mat('baju', (.10, .32, .85), .85); PUTIH = mat('putih', (.93, .94, .92), .5); HITAM = mat('hitam', (.012, .012, .02), .3, coat=.6); BAJA = metal('baja', (.62, .65, .70), .28)
AIR = mat('air', (.02, .35, .95), .10, coat=1, emit=.25); MERAH = mat('merah', (.85, .05, .04), .35, coat=.6)
def nyala(nm, c, k):
    m = mat(nm, c, 1, emit=k); I = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs; I['Base Color'].default_value = (0, 0, 0, 1); I['Specular IOR Level'].default_value = 0; return m
A1 = nyala('api1', (1, .045, .0), .75); A2 = nyala('api2', (1, .20, .0), 1.05); A3 = nyala('api3', (1, .56, .01), 1.2)
def latar(g, m, tekstur='papan', y=3.2, ukuran=4): grup(g); return foto(box((16, .3, 12), m, (0, y, 4), bev=0), tekstur, ukuran, .7, .8)
def tetes(g, m, r):
    """maskot tetes: badan bulat + ujung runcing"""
    e, ey = mascot(g, m, r); lathe([(.985 * r, 1.12 * r), (.80 * r, 1.46 * r), (.50 * r, 1.88 * r), (.24 * r, 2.26 * r), (.08 * r, 2.52 * r), (0, 2.60 * r)], m, e); sph(.12 * r, PUTIH, (-.42 * r, -.62 * r, 1.52 * r), (.6, .4, 1.3), e); return e, ey
def lompat(M, t, x, y, t0, besar=1., goyang=.16):
    """maskot melompat-lompat mengikuti ketukan dengan gepeng saat mendarat"""
    q = abs(math.sin((t - t0) * math.pi / .9375)); z = .30 * q; s = 1 + .10 * max(0, .25 - q) / .25; M.location = (x, y, z); M.scale = (besar * s, besar * s, besar / s); M.rotation_euler = (0, 0, goyang * math.sin(t * 1.9))
def keran(g, z=4.2):
    """keran dinding + aliran air; kembali (aliran, tetesan) -> alir()"""
    grup(g); cyl(.26, 1.7, BAJA, (0, 1.0, z), (PIH, 0, 0)); sph(.34, BAJA, (0, .15, z)); cyl(.24, .8, BAJA, (0, .1, z - .4)); cyl(.30, .16, HITAM, (0, .1, z - .82)); cyl(.10, .5, BAJA, (0, .5, z + .4)); box((1.1, .24, .2), MERAH, (0, .5, z + .68), bev=.08)
    return cyl(.17, 1, AIR, (0, .1, 0)), [sph(1, AIR, seg=14) for _ in range(20)], z - .9
def alir(K, t, bawah, a=1., lebar=1.):
    s, D, z = K; h = max(.01, (z - bawah) * a); s.scale = (1 + .10 * math.sin(t * 23), 1, h); s.location = (0, .1, z - h / 2); s.hide_render = a < .02
    for i, o in enumerate(D): q = (t * 1.9 + i / 20) % 1; an = i * 2.4; o.hide_render = a < .95; r = .09 * (1.2 - q); o.location = (math.cos(an) * q * 1.2 * lebar, .1 + math.sin(an) * q * .6 - .1, bawah + 1.0 * q - 1.9 * q * q); o.scale = (r, r, r)
def lidah(m, nm='lidah'):
    P = [(0, 0), (.26, .03), (.40, .13), (.43, .25), (.36, .42), (.24, .60), (.12, .80), (.04, .94), (0, 1)]; n = 20
    v = [(r * math.cos(6.28319 * i / n) + .09 * math.sin(z * 5.2) * z, r * math.sin(6.28319 * i / n), z) for r, z in P for i in range(n)]
    return reg(mesh(nm, v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(P) - 1) for i in range(n)], m))
def kulit_potong(g, warna=((.88, .50, .34), (.80, .22, .20), (.95, .72, .30))):
    """penampang kulit 3 lapis: epidermis, dermis, lemak; permukaan di z=2.2"""
    latar(g, mat('latkul' + g, (.10, .20, .36), .9), 'batu', 3.6, 4); m = [mat('lap%d%s' % (i, g), c, .6, sss=.1) for i, c in enumerate(warna)]; box((5.4, 1.6, .55), m[0], (0, .8, 1.92), bev=.06); box((5.4, 1.6, 1.0), m[1], (0, .8, 1.13), bev=.03); box((5.4, 1.6, 1.0), m[2], (0, .8, .12), bev=.03)
    for i in range(9): sph(.30, m[2], (-2.4 + i * .6, .02, .02 + .24 * (i % 2)), (1, .5, .9), seg=16)
    return m
def palang(m, par_, s=1., y=0): box((.9 * s, .1, .3 * s), m, (0, y, 0), p=par_, bev=.02); box((.3 * s, .12, .9 * s), m, (0, y - .02, 0), p=par_, bev=.02)      # tanda palang merah
def rantai(O, P, R):
    """letakkan bola-bola O sepanjang titik P (interpolasi) dengan jari-jari R(u)"""
    n = len(O); L = [0]
    for a, b in zip(P, P[1:]): L.append(L[-1] + (Vector(b) - Vector(a)).length)
    for i, o in enumerate(O):
        u = i / (n - 1); s = u * L[-1]; k = next((j for j in range(len(P) - 1) if s <= L[j + 1] + 1e-6), len(P) - 2); f = (s - L[k]) / max(1e-6, L[k + 1] - L[k]); o.location = Vector(P[k]).lerp(Vector(P[k + 1]), f); r = R(u); o.scale = (r, r, r)
