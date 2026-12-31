"""Balapan #4: menyelam ke laut dalam. Semua berenang; finis di kapal selam."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../template/balap8bit'))
from lomba import *
UNDI = ['JUL', 'APR', 'AGU', 'MAR', 'JUN', 'FEB', 'JAN', 'NOV', 'SEP', 'DES', 'OKT', 'MEI']      # SystemRandom, 31 Des 2026
def gel(K, n=14, c='bfeaff', f=.9):
    for i in range(n): r = random.Random(i); x = round(r.randrange(300) - K.c * f) % 220 - 20; q = (K.t * r.uniform(.12, .3) + r.random()) % 1; k = r.randrange(1, 4); K.d.ellipse((x - k, GY - 130 * q - k, x + k, GY - 130 * q + k), outline=hx(c))
def ikan(d, x, y, r, c, t, garis=None, arah=1):
    e = arah; w = 3 * math.sin(t * 12 + x * .1); d.polygon([(x - e * r, y), (x - e * r * 1.8, y - r * .7 + w), (x - e * r * 1.8, y + r * .7 + w)], fill=c, outline=OUT); bola(d, x, y, r, c, r * .68)
    if garis: d.line((x - 1, y - r * .6, x - 1, y + r * .6), fill=garis, width=3)
    d.rectangle((x + e * r * .5 - 1, y - 2, x + e * r * .5, y - 1), fill=OUT)
def rumput(K, c, f, h, y0=GY, w=17):
    for i in range(16):
        x = round(i * w - K.c * f) % (w * 16) - 30; hh = h + i * 7 % 12
        for y in range(0, hh, 3): s = 4 * math.sin(K.t * 2 + y * .15 + i); K.d.rectangle((x + s, y0 - y, x + 3 + s, y0 - y + 3), fill=c if y % 6 else mix(c, WHITE, .2))
def r1(K):
    for i in range(5): x = round(i * 52 - K.c * .2) % 260 - 40; K.d.polygon([(x, 60), (x + 16, 60), (x + 4 + 6 * math.sin(K.t + i), GY), (x - 26, GY)], fill=hx('4fc8e8'))
    for i in range(9): x = round(i * 40 - K.c * .55) % 360 - 40; c = (hx('ff7a9a'), hx('ffb04a'), hx('c87aff'))[i % 3]; [K.d.line((x, GY, x + a, GY - h), fill=c, width=6) for a, h in ((-11, 26), (0, 38), (12, 24))]; [bola(K.d, x + a, GY - h, 4, c) for a, h in ((-11, 26), (0, 38), (12, 24))]
    for i in range(6): ikan(K.d, round(i * 47 + K.t * 16 - K.c * .4) % 260 - 30, 104 + i * 13 % 50, 6, (YEL, hx('ff8a3a'), hx('6fe0ff'))[i % 3], K.t)
    gel(K)
def anem(K):
    x = K.S(K.XO); d = K.d
    for i in range(23): a = -66 + i * 6; h = 34 + i * 5 % 9 - abs(a) * .1; s = 6 * math.sin(K.t * 3 + i * .5); d.line((x + a * .8, GY + 2, x + a + s, GY - h), fill=OUT, width=6); d.line((x + a * .8, GY + 2, x + a + s, GY - h), fill=hx('ff8ad0'), width=4); d.ellipse((x + a + s - 3, GY - h - 3, x + a + s + 3, GY - h + 3), fill=hx('ffe0f4'), outline=OUT)
    ikan(d, x - 20 + 8 * math.sin(K.t * 2), GY - 14, 8, hx('ff8a2a'), K.t, WHITE)
def r2(K):
    gel(K, 10, '4a8ac0')
    for i in range(24): r = random.Random(i + 9); x = round(r.randrange(300) - K.c * .3) % 210 - 10; y = r.randrange(80, GY); K.d.point((x, y), hx('9fe8ff')) if math.sin(K.t * 3 + i) > 0 else None
    for i in range(3): x = round(i * 90 - K.c * .35) % 270 - 30; y = 118 + i * 17 + 5 * math.sin(K.t * 1.5 + i); K.d.pieslice((x - 12, y - 11, x + 12, y + 11), 180, 360, fill=hx('8f8aff'), outline=OUT); [K.d.line((x + a, y, x + a + 3 * math.sin(K.t * 3 + a), y + 18), fill=hx('c0b8ff')) for a in (-8, -3, 3, 8)]
    rumput(K, hx('1f5a7a'), .7, 26)
def gurita(K):
    x, y = K.S(K.XO) + 6, GY - 26 + 3 * math.sin(K.t * 2); d = K.d; c = hx('ff6a4a')
    for i in range(6): a = -26 + i * 10.4; P = [(x + a * .5, y + 8), (x + a, y + 18 + 3 * math.sin(K.t * 4 + i)), (x + a * 1.4 + 4 * math.sin(K.t * 3 + i), y + 26)]; d.line(P, fill=OUT, width=9); d.line(P, fill=c, width=6)
    bola(d, x, y - 8, 20, c, 22); [(d.ellipse((x + q * 8 - 5, y - 9, x + q * 8 + 5, y + 3), fill=WHITE, outline=OUT), d.rectangle((x + q * 8 - 2, y - 5, x + q * 8 + 1, y - 1), fill=OUT)) for q in (-1, 1)]
def tinta(K):
    t0 = min(K.L.KELUAR[b] for b in K.L.kel[1]) - .25; q = K.t - t0
    if 0 < q < 3.0:
        for i in range(26): r = random.Random(i); a = r.uniform(0, 6.28); k = eo_(q / .9) * r.uniform(14, 66); s = r.uniform(5, 14) * min(1, q * 2) * (1 - max(0, q - 1.5) / 1.5); x = K.S(K.XO) - 10 + k * math.cos(a); y = GY - 40 + k * .62 * math.sin(a) - 6 * q; K.d.ellipse((x - s, y - s, x + s, y + s), fill=mix(hx('140a24'), hx('3a2a5a'), r.random() * .6)) if s > 1 else None
eo_ = lambda x: 1 - (1 - min(1, max(0, x)))**3
def r3(K):
    for i in range(30): r = random.Random(i + 50); x = round(r.randrange(300) - K.c * .4) % 200 - 10; y = (r.randrange(150) + K.t * 7) % 150 + 60; K.d.point((x, y), hx('5a6a9a'))
    for i in range(5): x = round(i * 61 - K.c * .5) % 300 - 40; y = 96 + i * 23 % 70; k = .5 + .5 * math.sin(K.t * 4 + i * 2); K.d.ellipse((x, y, x + 3, y + 3), fill=mix(hx('0a0a24'), hx('5affd0'), k))
def pemancing(K):
    d = K.d; t = K.t; tm = [K.L.KELUAR[b] for b in K.L.kel[2]]; x = K.S(K.XO) + 30; y = GY - 42 + 4 * math.sin(t * 1.6); gig = max([math.sin(math.pi * min(1, max(0, (t - q + .35) / .7))) for q in tm]); K.mulut = (x - 14, y + 4); r = 34
    ux, uy = x - 44 + 3 * math.sin(t * 2), y - 44; g = 13 + 3 * math.sin(t * 6)
    for k, c in ((g * 2, '10183a'), (g * 1.4, '1c3a5a'), (g, '3a8a9a')): d.ellipse((ux - k, uy - k, ux + k, uy + k), fill=hx(c))
    d.line([(x + 2, y - r + 6), (x - 10, y - r - 18), (ux, uy)], fill=OUT, width=5); d.line([(x + 2, y - r + 6), (x - 10, y - r - 18), (ux, uy)], fill=hx('5a4a7a'), width=2); bola(d, ux, uy, 5, hx('d8fff0'))
    d.polygon([(x + 28, y), (x + 52, y - 20), (x + 47, y), (x + 52, y + 20)], fill=hx('4a3a6a'), outline=OUT); bola(d, x + 4, y, r, hx('5a4680'), 30); m = 7 + 17 * gig; d.pieslice((x - 36, y - m, x + 16, y + m + 8), 100, 260, fill=OUT); d.ellipse((x - 34, y - m + 3, x + 6, y + m + 5), fill=hx('2a0a1a'))
    for i in range(6): X = x - 30 + i * 6; d.polygon([(X, y - m + 2 + abs(i - 3)), (X + 4, y - m + 2 + abs(i - 3)), (X + 2, y - m + 11)], fill=WHITE); d.polygon([(X, y + m + 6 - abs(i - 3)), (X + 4, y + m + 6 - abs(i - 3)), (X + 2, y + m - 4)], fill=WHITE)
    d.ellipse((x + 2, y - 21, x + 14, y - 9), fill=hx('ffe07a'), outline=OUT); d.rectangle((x + 5, y - 17, x + 8, y - 13), fill=OUT); d.line((x + 1, y - 23, x + 13, y - 19), fill=OUT, width=2)
def r4(K):
    r3(K)
    for k in range(4): q = (K.t * .55 + k / 4) % 1; y = 62 + 100 * q; [K.d.polygon([(X - 7, y), (X + 7, y), (X, y + 8)], fill=mix(hx('0a1030'), hx('4a7ac8'), math.sin(math.pi * q))) for X in range(20, W, 46)]
    for i in range(6): x = round(i * 58 - K.c * .7) % 340 - 40; K.d.ellipse((x - 26, GY - 16, x + 26, GY + 14), fill=hx('1c2a4a'))
def r5(K):
    d = K.d
    for i in range(5):
        x = round(i * 78 - K.c * .8) % 390 - 60
        for k in range(8): q = (K.t * .7 + k / 8 + i * .2) % 1; s = 5 + 15 * q; X = x + 10 * math.sin(q * 5 + K.t * 2 + i) * q; d.ellipse((X - s, 156 - 90 * q - s, X + s, 156 - 90 * q + s), fill=mix(hx('4a4a5a'), hx('1a2038'), q))
        d.polygon([(x - 19, GY), (x - 9, 160), (x + 9, 160), (x + 19, GY)], fill=hx('5a3a3a'), outline=OUT); d.rectangle((x - 8, 158, x + 8, 162), fill=hx('ff7a2a')); [d.line((x - 14 + j * 7, GY - 4, x - 13 + j * 7, GY - 14 - j * 5 % 9), fill=WHITE, width=3) for j in range(5)]; [d.rectangle((x - 15 + j * 7, GY - 18 - j * 5 % 9, x - 12 + j * 7, GY - 14 - j * 5 % 9), fill=RED) for j in range(5)]
def juara(K, b, x, t):
    if t < 21.95: return dict(dy=30, pose='angkat', f=int(t * 12), putar=-40)
    for i in range(12): q = (t * 2.6 + i / 12) % 1; X = K.S(x) - 6 - 26 * q + 8 * math.sin(i * 3 + t * 5) * q; s = 2 + 6 * q; K.d.ellipse((X - s, GY - 34 + 50 * q - s, X + s, GY - 34 + 50 * q + s), fill=mix(hx('ffb04a'), hx('5a4a5a'), q), outline=OUT)
    return dict(dy=46 + 7 * math.sin(t * 6), pose='tengkurap', f=int(t * 10), putar=16)
def selam(K, f):
    d = K.d; x, y = f + 50, GY - 46 + 2 * math.sin(K.t * 2); kotak(d, x - 9, y - 40, x + 13, y - 18, hx('ffc61a')); kotak(d, x + 1, y - 54, x + 5, y - 41, hx('b8c4d8')); kotak(d, x - 5, y - 57, x + 5, y - 53, hx('b8c4d8')); bola(d, x, y, 46, hx('ffc61a'), 24); [(d.ellipse((x + q - 8, y - 9, x + q + 8, y + 7), fill=OUT), d.ellipse((x + q - 6, y - 7, x + q + 6, y + 5), fill=hx('9fe4ff')), d.line((x + q - 3, y - 2, x + q, y - 5), fill=WHITE)) for q in (-24, 0, 24)]
    d.rectangle((f - 5, 84, f + 45, 101), fill=OUT); [d.rectangle((f - 4 + i * 4, 85 + j * 4, f - 1 + i * 4, 88 + j * 4), fill=WHITE if (i + j) % 2 else OUT) for i in range(12) for j in range(4)]; d.line((f + 1, 101, f + 1, GY), fill=YEL, width=2)
R = [dict(cols=('0a5a9a', '1f9ac8', '5fd0e0', 'c8f8e8'), tanah=(hx('c8a06a'), hx('fff0c0')), latar=r1, depan=anem, judul=('ANEMON MENYENGAT', 'JANGAN DISENTUH', hx('ff8ad0')), keluar='sengat', suara=[('listrik', 0, .5, 1), ('zap', .15, .5, .8), ('gelembung', .5, .4, 1)]),
     dict(cols=('062a5a', '0a3a72', '14508a', '2a7aa0'), tanah=(hx('1a3a5a'), hx('4a8aa8')), latar=r2, depan=lambda K: (tinta(K), gurita(K)), judul=('TINTA GURITA', 'BIKIN HILANG ARAH', hx('ff8a6a')), keluar='hilang', pagar='2a5a8a', suara=[('lendir', -.2, .6, .7), ('cebur', 0, .3, .7), ('gelembung2', .4, .4, .8)]),
     dict(cols=('02020c', '05061a', '0a0c2a', '10143a'), tanah=(hx('0e1230'), hx('3a4a7a')), latar=r3, siap=pemancing, judul=('CAHAYA DI LAUT GELAP', 'ITU UMPAN!', hx('5affd0')), keluar='telan', jarak=36, pagar='2a2a5a', suara=[('wus_balik', -.35, .4, .7), ('berat', .1, .8, .8), ('remuk', .3, .7, .7)]),
     dict(cols=('02030f', '060a24', '0c1636', '1a2a4a'), tanah=(hx('141e3a'), hx('4a5a8a')), latar=r4, judul=('MAKIN DALAM', 'TEKANAN MAKIN BESAR', hx('8fb8ff')), keluar='gepeng', pagar='3a4a7a', suara=[('hantam', 0, .5, 1.2), ('remuk', .1, .8, .6), ('pegas', .35, .4, .8)]),
     dict(cols=('05060f', '140a1a', '3a1420', '7a2f1a'), tanah=(hx('2a1a1f'), hx('ff8a4a')), latar=r5, judul=('CEROBONG AIR PANAS', 'DI DASAR LAUT', hx('ff9a3c')), judul2=('AIR PANAS NAIK', 'IKUT TERDORONG!', YEL), pagar='7a3a2a', suara=[])]
L = Lomba(__file__, UNDI, R, chip1='MENYELAM KE DASAR', seed=14, juara=juara, garis_finis=selam, melayang=True, podium=('062a5a', '1a7ab0', '4ad0c0', 'fff0a0'))
if __name__ == '__main__': L.jalan()
