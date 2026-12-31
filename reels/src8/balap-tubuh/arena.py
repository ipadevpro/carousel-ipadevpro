"""Balapan #2: perjalanan makanan di dalam perut. Finis di toilet."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../template/balap8bit'))
from lomba import *
UNDI = ['NOV', 'JUN', 'OKT', 'SEP', 'MAR', 'AGU', 'JAN', 'APR', 'DES', 'MEI', 'FEB', 'JUL']      # SystemRandom, 31 Des 2026
def dinding(K, c1, c2, h=20, w=34):
    """dinding saluran bergelombang di atas (berdenyut)"""
    o = round(K.c * .8) % w
    for i in range(-1, 8): x = i * w - o; y = 84 + 4 * math.sin(K.t * 3 + i); K.d.ellipse((x - 3, y - 14, x + w + 3, y + h), fill=c2); K.d.ellipse((x, y - 14, x + w, y + h - 5), fill=c1); K.d.line((x + 9, y + h - 12, x + 17, y + h - 9), fill=mix(c1, WHITE, .5), width=2)
def wajah(d, x, y, c, r, t):
    bola(d, x, y, r, c); k = 1 if (t * .9 + x * .01) % 2 > .12 else 0
    for q in (-1, 1): d.rectangle((x + q * r * .4 - 1, y - 2 * k, x + q * r * .4, y + 1), fill=OUT)
    d.line((x - 2, y + r * .45, x + 1, y + r * .45), fill=OUT)
def l1(K):
    for i in range(-3, 12):
        x = round(i * 38 - K.c * .5) + 10
        for k, c in ((0, 'c9486a'), (5, 'e0708a')): K.d.arc((x - 26 + k, 60, x + 26 + k, GY + 30), 270, 90, fill=hx(c), width=5)
    dinding(K, hx('f08aa0'), hx('b03a5a'))
def b1(K):
    x = K.S(K.XO); d = K.d; d.rectangle((x - 40, GY, x + 40, H), fill=OUT); d.rectangle((x - 38, GY, x + 38, H), fill=hx('2f6fb0'))
    for i in range(9): y = GY + 8 + i * 13; d.arc((x - 38, y - 8, x + 38, y + 8), 10, 170, fill=hx('7fc0f0'), width=3)
    for i in range(6): q = (K.t * .8 + i / 6) % 1; d.line((x - 28 + i * 11, GY + 90 - 80 * q, x - 28 + i * 11, GY + 82 - 80 * q), fill=WHITE)
def d1(K):
    x = K.S(K.XO); buka = max([math.sin(math.pi * min(1, max(0, (K.t - s_ + .1) / 1.0))) for b in K.L.kel[0] for s_ in [K.L.KELUAR[b]]]); a = -1.05 * buka; X0, Y0 = x - 40, GY + 1; P = [(0, -3), (81, -3), (84, 0), (81, 4), (0, 4)]
    P = [(X0 + u * math.cos(a) - v * math.sin(a), Y0 + u * math.sin(a) + v * math.cos(a)) for u, v in P]; K.d.polygon(P, fill=hx('ff9ab0'), outline=OUT); bola(K.d, X0, Y0, 4, hx('e0506a'))
    tulis(K.im, 'KE PARU', x, GY + 22, WHITE)
def l2(K):
    dinding(K, hx('d8703a'), hx('8a2f2a'), 34, 46)
    for i in range(10): x = round(i * 31 - K.c * .6) % 220 - 20; q = (K.t * .5 + i * .37) % 1; K.d.ellipse((x, 190 - 80 * q, x + 5, 195 - 80 * q), outline=hx('ffe07a'))
def d2(K):
    a, b = K.S(K.XO - 62), K.S(K.XO + 62); d = K.d; d.rectangle((a - 3, GY - 3, b + 3, GY + 40), fill=OUT); d.rectangle((a, GY - 3, b, GY + 38), fill=hx('b8d82a'))
    for x in range(max(0, a), min(W, b)): y = GY - 5 + round(1.6 * math.sin(x * .25 + K.t * 6)); d.line((x, y, x, GY - 1), fill=hx('e6f76a')); d.point((x, y), WHITE)
    for i in range(16): r = random.Random(i); x = a + 6 + r.random() * (b - a - 12); q = (K.t * r.uniform(.5, 1) + r.random()) % 1; k = r.randrange(1, 4); d.ellipse((x - k, GY + 34 - 38 * q, x + k, GY + 34 - 38 * q + 2 * k), fill=hx('f4ff9a'), outline=hx('7f9a12'))
    if a > -30 and b < W + 30: tulis(K.im, 'ASAM LAMBUNG', (a + b) / 2, GY + 18)
def g2(K, b, x, i): return dict(dy=-3 + 9 * abs(math.sin(K.t * 9 + i)), pose='lompat') if abs(x - K.XO) < 62 else {}
def vili(K, f, h, c, w, y0):
    for i in range(-2, 40):
        x = i * w - round(K.c * f) % w; j = i + round(K.c * f) // w; hh = h + (j * 7) % 9; s = 5 * math.sin(K.t * 2.4 + j * .9); K.d.line((x, y0, x + s * .4, y0 - hh * .5, x + s, y0 - hh), fill=OUT, width=w - 1); K.d.ellipse((x + s - w / 2 + 1, y0 - hh - 5, x + s + w / 2 - 1, y0 - hh + 6), fill=OUT); K.d.line((x, y0, x + s * .4, y0 - hh * .5, x + s, y0 - hh), fill=c, width=w - 4); K.d.ellipse((x + s - w / 2 + 2, y0 - hh - 4, x + s + w / 2 - 2, y0 - hh + 5), fill=c); K.d.line((x + s - 1, y0 - hh, x + s * .4 - 1, y0 - hh * .4), fill=mix(c, WHITE, .45))
def l3(K): dinding(K, hx('ff8ab8'), hx('a02a6a'), 16, 28); vili(K, .6, 62, hx('d0508a'), 15, GY + 2)
def b3(K):
    d = K.d; d.rectangle((K.X0, GY + 34, K.X1, GY + 66), fill=OUT); d.rectangle((K.X0, GY + 36, K.X1, GY + 64), fill=hx('d8202f')); d.rectangle((K.X0, GY + 36, K.X1, GY + 39), fill=hx('ff6a6a'))
    for i in range(14): x = K.X0 + (i * 26 + K.t * 70) % max(1, K.X1 - K.X0); y = GY + 50 + 7 * math.sin(i * 2); d.ellipse((x - 5, y - 4, x + 5, y + 4), fill=hx('ff8a8a'), outline=hx('a01020')); d.line((x - 2, y, x + 2, y), fill=hx('c03040'))
def d3(K): vili(K, 1.0, 9, hx('ff9ac4'), 11, GY + 6)
def l4(K):
    for i in range(-2, 9):
        x = round(i * 58 - K.c * .6) + 30; K.d.ellipse((x - 34, 96, x + 34, GY + 26), fill=hx('8a4a5a')); K.d.ellipse((x - 27, 104, x + 27, GY + 12), fill=hx('a8606a'))
    dinding(K, hx('c08070'), hx('5f2c3c'), 26, 52)
    for i in range(7): x = round(i * 47 - K.c * .75) % 240 - 20; wajah(K.d, x, 150 + 22 * math.sin(K.t * 1.4 + i * 2), (hx('7fe07a'), hx('6fc0ff'), hx('d08aff'))[i % 3], 6, K.t)
def l5(K):
    l4(K)
    for i in range(12): x = round(i * 29 - K.c * .9) % 230 - 20; q = (K.t * .6 + i * .31) % 1; bola(K.d, x, GY - 8 - 90 * q, 2 + 5 * q, hx('b8e05a'))
def juara(K, b, x, t):
    if t < 22.0: return dict(dy=16 * math.sin(math.pi * (t - 21.5) / .5), pose='angkat', f=int(t * 12), putar=-80 * ease(t, 21.5, 22.0))
    for i in range(9): q = (t * 3.2 + i / 9) % 1; bola(K.d, K.S(x) - 14 - 42 * q, GY - 22 + 9 * math.sin(i * 2.4) * q * 2, 2 + 7 * q, mix(hx('d8f06a'), hx('6f9a2a'), q))
    return dict(dy=12 + 3 * math.sin(t * 14), pose='tengkurap', f=int(t * 10))
def g5(K, b, x, i): return dict(pose='lari', f=int(K.t * 18) % 8)
def toilet(K, f):
    im, d = K.im, K.d; x = f + 34; kotak(d, x + 22, GY - 74, x + 46, GY - 28, hx('e8f0ff')); kotak(d, x + 28, GY - 68, x + 36, GY - 64, hx('ffd23f')); kotak(d, x - 4, GY - 14, x + 26, GY, hx('cfdcf2')); d.pieslice((x - 26, GY - 62, x + 38, GY - 4), 0, 180, fill=OUT); d.pieslice((x - 24, GY - 62, x + 36, GY - 6), 0, 180, fill=hx('e8f0ff')); kotak(d, x - 27, GY - 36, x + 38, GY - 30, WHITE); d.ellipse((x - 19, GY - 35, x + 30, GY - 31), fill=hx('4aa8e0')); d.line((x - 16, GY - 24, x - 10, GY - 16), fill=WHITE, width=2)
    d.rectangle((f - 5, 100, f + 78, 117), fill=OUT); [d.rectangle((f - 4 + i * 4, 101 + j * 4, f - 1 + i * 4, 104 + j * 4), fill=WHITE if (i + j) % 2 else OUT) for i in range(20) for j in range(4)]
    for q in (0, 72): d.rectangle((f + q - 1, 117, f + q + 3, GY), fill=OUT); d.rectangle((f + q, 117, f + q + 2, GY), fill=YEL)
R = [dict(cols=('5a1030', 'b83a5a', 'f0808a', 'ffb8a8'), tanah=(hx('a83a58'), hx('ff9ab0')), latar=l1, belakang=b1, depan=d1, judul=('KATUP TELAT MENUTUP', 'SALAH JALUR = BATUK!', CYAN), keluar='batuk', jarak=22, suara=[('jatuh', .02, .3, 1.5), ('wus', .5, .6, .7), ('peluit_turun', .55, .28, 1.3)]),
     dict(cols=('3a0a14', '8a2f1a', 'd8702a', 'ffc04a'), tanah=(hx('7a2f2a'), hx('ffa05a')), latar=l2, depan=d2, gerak=g2, judul=('ASAM LAMBUNG + ENZIM', 'MENGURAI MAKANAN', YEL), keluar='larut', jarak=34, pagar='c0504a', suara=[('cebur', 0, .35, 1), ('desis', .15, .35, 1), ('gelembung', .4, .4, 1), ('gelembung2', .7, .4, 1.2)]),
     dict(cols=('3a0a3a', '8a1f5a', 'd8488a', 'ff9ab8'), tanah=(hx('b03a6a'), hx('ff9ac4')), latar=l3, belakang=b3, depan=d3, judul=('VILI USUS HALUS', 'MENYERAP NUTRISI', hx('ff9ac4')), keluar='serap', jarak=30, pagar='d0508a', chip='MASUK KE DARAH', suara=[('lendir', 0, .5, 1), ('gelembung', .3, .5, .8), ('tetes', .95, .5, 1)]),
     dict(cols=('2a1028', '5a2a3a', '8a4a4a', 'b87a5a'), tanah=(hx('6a3a3a'), hx('d0988a')), latar=l4, judul=('USUS BESAR MENYERAP', 'SISA AIR', hx('6fd0ff')), keluar='kering', pagar='a8606a', suara=[('tetes', .1, .5, 1.2), ('tetes', .4, .4, 1.5), ('peluit_turun', .2, .3, .8)]),
     dict(cols=('1a2a10', '3f5a1a', '7f8a2a', 'c0b04a'), tanah=(hx('4f4a22'), hx('c8d05a')), latar=l5, gerak=g5, judul=('SERAT SULIT DICERNA', 'BISA SAMPAI AKHIR', YEL), judul2=('BAKTERI BIKIN GAS', 'DORONGAN TERAKHIR!', hx('c8f04a')), pagar='6f8a2a', suara=[])]
L = Lomba(__file__, UNDI, R, chip1='BALAPAN DI PERUT', seed=5, juara=juara, garis_finis=toilet, podium=('1a5a6a', '2f9a8a', 'b8d84a', 'fff0a0'))
if __name__ == '__main__': L.jalan()
