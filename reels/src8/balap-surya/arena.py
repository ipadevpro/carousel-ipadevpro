"""Balapan #3: tata surya, urut menjauh dari Matahari: Venus, Jupiter, Saturnus, Uranus, Neptunus."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../template/balap8bit'))
from lomba import *
UNDI = ['MAR', 'MEI', 'JUN', 'SEP', 'JAN', 'AGU', 'NOV', 'JUL', 'APR', 'DES', 'FEB', 'OKT']      # SystemRandom, 31 Des 2026
def bintangan(K, n=80, seed=4, y1=200):
    r = random.Random(seed)
    for i in range(n):
        x = (r.randrange(400) - round(K.c * .08)) % 200; y = r.randrange(40, y1); a = r.random()
        if a + .3 * math.sin(K.t * 3 + i) > .25: K.d.point((x, y), WHITE if a > .5 else hx('8f9cff'))
def awan(K, c, y, f, w=46, n=9, seed=0, v=0):
    for i in range(n): x = round(i * w - K.c * f + v * K.t) % (w * n) - w; j = (i * 7 + seed) % 11; K.d.ellipse((x, y - 6 - j, x + w, y + 10), fill=c); K.d.ellipse((x + 10, y - 13 - j, x + w - 12, y + 6), fill=mix(c, WHITE, .18))
def v1(K):
    d = K.d
    awan(K, hx('e8a83a'), 98, .15, 60, 7, 2, 3); awan(K, hx('d8882a'), 116, .25, 52, 8, 5, 5)
    for i in range(-1, 8):
        x = round(i * 74 - K.c * .5) + 20; d.polygon([(x - 40, GY), (x - 9, 158), (x + 9, 158), (x + 40, GY)], fill=hx('6a2414'), outline=OUT); d.polygon([(x - 9, 158), (x + 9, 158), (x + 5, 172), (x + 1, 166), (x - 4, 180)], fill=hx('ff7a1a')); d.line((x - 6, 158, x + 6, 158), fill=YEL, width=2)
        for k in range(4): q = (K.t * .5 + k * .25 + i * .1) % 1; s = 3 + 8 * q; d.ellipse((x - s + 6 * math.sin(q * 5), 154 - 40 * q - s, x + s + 6 * math.sin(q * 5), 154 - 40 * q + s), fill=mix(hx('7a3a1a'), hx('d8882a'), q))
def vd(K):
    x = K.S(K.XO)
    for i in range(3): bola(K.d, x - 34 + i * 34, GY + 26 + 4 * math.sin(K.t * 3 + i), 7, hx('ff7a1a'))
    for i in range(12): y0 = 150 + i * 5; X = (i * 53 + 20) % 180; q = math.sin(K.t * 7 + i); K.d.line((X, y0, X + 3 * q, y0 - 6, X - 3 * q, y0 - 12), fill=hx('ffd98a'))
def j1(K):
    P = [hx(q) for q in ('e8c8a0', 'c08a5a', 'f0dcc0', 'a8623a', 'e0b088', 'c89a6a', 'f4e4cc')]; y = 60
    for i in range(12):
        h = 9 + (i * 5) % 8; c = P[i % 7]
        for x in range(W): o = round(3 * math.sin((x + K.c * (.2 + i * .04)) * .06 + i * 2)); K.d.line((x, y + o, x, y + h + 6), fill=c)
        y += h
    x = K.S(K.XO) // 2 + 60; K.d.ellipse((x - 36, 112, x + 36, 152), fill=hx('8a2f1a')); K.d.ellipse((x - 32, 115, x + 32, 149), fill=hx('d8552f')); a = K.t * 2
    for k in (24, 15, 7): K.d.arc((x - k, 132 - k * .5, x + k, 132 + k * .5), math.degrees(a) % 360, math.degrees(a) % 360 + 230, fill=hx('ffb08a'), width=2)
def jd(K):
    for i in range(12): x = round(i * 34 - K.c * 1.0 + 9 * math.sin(K.t + i)) % 400 - 40; K.d.ellipse((x - 4, GY - 5 + 2 * math.sin(K.t * 3 + i), x + 42, GY + 16), fill=hx('f4e4cc')); K.d.ellipse((x + 6, GY - 1, x + 36, GY + 18), fill=hx('e0b088'))
    for k in range(5): y = GY + 24 + k * 16; [K.d.line((x, y + 3 * math.sin((x + K.c) * .05 + k), x + 9, y + 3 * math.sin((x + 9 + K.c) * .05 + k)), fill=(hx('a8623a'), hx('e8c8a0'))[k % 2], width=5) for x in range(0, W, 9)]
def jg(K, b, x, i): u = (K.t * 1.9 + i * .37) % 1; return dict(dy=22 * 4 * u * (1 - u), pose='lompat')
def s1(K):
    bintangan(K); d = K.d; x = K.S(K.XO) // 4 + 78; d.arc((x - 66, 108, x + 66, 150), 180, 360, fill=hx('c8a86a'), width=5); d.arc((x - 56, 112, x + 56, 146), 180, 360, fill=hx('f0dca0'), width=3); bola(d, x, 128, 32, hx('e8c078'))
    for k, c in ((-14, 'f4dca0'), (-3, 'c8964a'), (9, 'f4dca0')): q = math.sqrt(32**2 - k * k); d.line((x - q + 2, 128 + k, x + q - 3, 128 + k), fill=hx(c), width=3)
    d.arc((x - 66, 108, x + 66, 150), 0, 180, fill=hx('c8a86a'), width=5); d.arc((x - 56, 112, x + 56, 146), 0, 180, fill=hx('f0dca0'), width=3)
def batu(d, x, y, r, c, a):
    P = [(x + r * (1 if i % 2 else .78) * math.cos(a + i * .9), y + r * (1 if i % 3 else .8) * math.sin(a + i * .9)) for i in range(7)]; d.polygon(P, fill=c, outline=OUT); d.line((P[3], P[4]), fill=mix(c, WHITE, .7)); d.point((x, y), mix(c, OUT, .4))
def sd(K):
    for i in range(34): r = random.Random(i); x = round(r.randrange(320) - K.c * 1.0) % 320 - 40; y = GY + 6 + r.randrange(84); batu(K.d, x, y + 2 * math.sin(K.t * 2 + i), r.randrange(4, 11), (hx('bfe6ff'), hx('a8927a'), hx('e8f6ff'))[i % 3], i + K.t * .4)
    for b in K.L.kel[2]:
        tm = K.L.KELUAR[b]; q = K.t - tm
        if -.7 < q < .8: X = K.S(K.L.xr(b, tm)); batu(K.d, X + 8 - 190 * q, GY - 16 - 90 * q if q < 0 else GY - 16 + 60 * q, 12, hx('bfe6ff'), K.t * 9); [K.d.line((X + 22 - 190 * q + k * 5, GY - 24 - 90 * q - k * 5, X + 30 - 190 * q + k * 5, GY - 32 - 90 * q - k * 5), fill=WHITE) for k in range(3)] if q < 0 else None
def u1(K):
    d = K.d; bintangan(K, 40, 7, 130); x = K.S(K.XO) // 4 + 70; d.arc((x - 9, 84, x + 9, 164), 90, 270, fill=hx('5fa8b8'), width=2); bola(d, x, 124, 26, hx('9ff0f0')); d.arc((x - 9, 84, x + 9, 164), 270, 90, fill=hx('d8ffff'), width=2)
    awan(K, hx('5fb8c8'), GY - 12, .5, 40, 9, 3, -6); awan(K, hx('8fe0e8'), GY, .8, 34, 10, 6, -10)      # tanpa permukaan padat: hanya awan
def ud(K):
    r = random.Random(2)
    for i in range(46): x = (r.randrange(260) - K.t * 34 - K.c) % 200 - 10; y = 62 + (r.randrange(200) + K.t * r.uniform(20, 50)) % (GY - 62); K.d.point((x, y), WHITE); K.d.point((x + 1, y), hx('bff6ff'))
def n1(K):
    for k in range(9):
        y = 72 + k * 15
        for x in range(0, W, 2): o = 4 * math.sin((x + K.c * .5 + K.t * 160) * .035 + k * 1.7); K.d.line((x, y + o, x, y + o + 7), fill=mix(hx('1f4ad8'), hx('3f8aff'), (k % 3) / 2))
    x = K.S(K.XO) // 3 + 40; K.d.ellipse((x - 30, 118, x + 30, 146), fill=hx('14206a')); K.d.arc((x - 34, 114, x + 34, 150), 200, 340, fill=WHITE, width=2)
def nd(K):
    r = random.Random(3)
    for i in range(34): v = r.uniform(260, 420); x = (r.randrange(260) + K.t * v) % 260 - 50; y = r.randrange(70, GY); K.d.line((x, y, x + r.randrange(14, 34), y), fill=WHITE if i % 3 else hx('9fd0ff'))
def ng(K, b, x, i): return dict(pose='lari', f=int(K.t * 20) % 8, putar=-16 + 6 * math.sin(K.t * 17 + i))
def juara(K, b, x, t):
    if t < 22.0: return dict(dy=20 * ease(t, 21.5, 22.0), pose='angkat', f=int(t * 12), putar=-60 * ease(t, 21.5, 22.0))
    [K.d.line((K.S(x) - 16 - k * 5, GY - 40 + k * 5, K.S(x) - 34 - k * 7, GY - 40 + k * 5), fill=WHITE) for k in range(5)]; return dict(dy=20 + 7 * math.sin(t * 7), pose='tengkurap', f=int(t * 12), putar=8 * math.sin(t * 9))
R = [dict(cols=('6a2410', 'c8601a', 'f0a03a', 'ffd98a'), tanah=(hx('5a2214'), hx('ff9a4a')), latar=v1, belakang=vd, judul=('VENUS: 465 DERAJAT', 'PLANET TERPANAS', hx('ff9a3c')), keluar='meleleh', suara=[('api', 0, .4, 1), ('desis', .2, .4, .8), ('lendir', .5, .5, .8)]),
     dict(cols=('8a5a3a', 'c89a6a', 'e8c8a0', 'f4e4cc'), tanah=(hx('c08a5a'), hx('f4e4cc')), latar=j1, depan=jd, gerak=jg, judul=('JUPITER: PLANET GAS', 'TAK ADA TANAH PADAT', YEL), keluar='amblas', pagar='a8623a', suara=[('embus', 0, .5, 1.2), ('jatuh', .1, .4, 1)]),
     dict(cols=('05040f', '0c0a2a', '1c1648', '3a2a6a'), tanah=(hx('1c1848'), hx('bfe6ff')), latar=s1, depan=sd, judul=('CINCIN SATURNUS', 'PECAHAN ES DAN BATU', hx('f0dca0')), keluar='pental', jarak=34, pagar='c8a86a', suara=[('wus_balik', -.35, .4, 1), ('berat', 0, .8, 1), ('ledak8', 0, .45, 1.2), ('peluit_turun', .1, .3, 1)]),
     dict(cols=('062a3a', '0f5a72', '3fa8b8', 'b8f4f4'), tanah=(hx('2f7f9a'), WHITE), latar=u1, depan=ud, judul=('URANUS: MINUS 224', 'DERAJAT CELSIUS', CYAN), keluar='beku', pagar='5fc8d8', suara=[('kaca2', .15, .5, 1.5), ('zap2', .1, .3, 1.6)]),
     dict(cols=('06104a', '1430a0', '2f6af0', '8fc8ff'), tanah=(hx('10206a'), hx('8fc8ff')), latar=n1, depan=nd, gerak=ng, judul=('ANGIN NEPTUNUS', 'JUARA TATA SURYA', hx('8fc8ff')), judul2=('SUPERSONIK!', 'TERBAWA ANGIN', YEL), pagar='3f6ad8', suara=[])]
L = Lomba(__file__, UNDI, R, chip1='KELILING TATA SURYA', seed=9, juara=juara, podium=('0a0a3a', '3a1a8a', 'c83a9a', 'ffb04a'))
if __name__ == '__main__': L.jalan()
