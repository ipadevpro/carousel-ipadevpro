"""Baterai HP kembung: jangan ditusuk. Gas, korsleting, panas berantai."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../template/balap8bit"))
from sains import *
BIRU, HTM = hx('2a5ae8'), hx('2a2a3a')
@lru_cache(200)
def hp(kembung=8, layar=True, panas=0):
    """HP dari samping-depan dengan punggung menggembung ke kanan"""
    im, d = kanvas(110, 134); d.rounded_rectangle((8, 4, 74, 130), 9, fill=OUT); d.pieslice((74 - kembung - 8, 22, 74 + kembung + 8, 116), 270, 90, fill=OUT); d.pieslice((74 - kembung - 5, 25, 74 + kembung + 5, 113), 270, 90, fill=mix(hx('8a94b0'), hx('ff4a2a'), panas / 10)); d.rounded_rectangle((10, 6, 72, 128), 8, fill=hx('4a5070')); d.rectangle((14, 14, 68, 118), fill=hx('10204a') if layar else hx('0a0a14'))
    if layar:
        kotak(d, 28, 44, 52, 80, hx('4fc46a')); kotak(d, 35, 39, 45, 43, hx('4fc46a')); d.rectangle((31, 50, 49, 77), fill=hx('10204a')); d.rectangle((31, 66, 49, 77), fill=RED); d.rectangle((38, 54, 41, 61), fill=YEL); d.rectangle((38, 63, 41, 65), fill=YEL)
    d.ellipse((38, 121, 44, 126), fill=hx('8a94b0')); d.line((13, 12, 13, 110), fill=hx('8a9ad8')); return im
def meja(im, d, c1='3a2a6a', c2='5a4a9a'): dapur(im, d, c1, c2, '8a5a3a', 222)
def jarum(d, x, y, k=1): d.line((x, y, x + 52 * k, y), fill=OUT, width=6); d.line((x + 2, y, x + 52 * k, y), fill=hx('d8e0f0'), width=3); kotak(d, x + 40 * k, y - 6, x + 64 * k, y + 6, RED)
def a1(im, d, t, u):
    meja(im, d); k = 8 + round(8 * min(1, t / 1.4)) + round(1.5 * math.sin(t * 6)); putar_tempel(im, hp(k), 74, 156, 2 * math.sin(t * 5)); d = ImageDraw.Draw(im); e = pantul(t, 1.5, 2.1); x = lerp(200, 116, e) + 4 * math.sin(t * 9) * (t > 2.1); jarum(d, x, 158); tangan2(d, x + 52, 154, -1, k=.8)
    if t < 2: [d.arc((112 + r, 130, 128 + r, 186), 300, 60, fill=YEL, width=2) for r in (0, 8)]
def a2(im, d, t, u):
    meja(im, d, '4a1420', '8a2a2a'); putar_tempel(im, hp(14, False, 10), 74, 156, 3 * math.sin(t * 45)); d = ImageDraw.Draw(im); a = ease(t, 4.8, 5.4); asap(d, 112, 150, t, hx('8a8494'), 16, 84, 10 * a); api2(d, 116, 206, t, 2.1 * a); api2(d, 82, 104, t, .9 * a, 3)
    for i in range(26): r = random.Random(i); q = (t * 1.6 + r.random()) % 1; an = r.uniform(-2.6, .6); X = 114 + math.cos(an) * 80 * q; Y = 158 + math.sin(an) * 80 * q + 50 * q * q; d.rectangle((X, Y, X + 2, Y + 2), fill=(YEL, WHITE, hx('ff8a2a'))[i % 3])
    if t > 7.35: besar(im, 'MAR', 150, 224, 2.2, 'angkat', int(t * 14)); return dekat(im, 112, 156, 1.5)
def lapis(d, x0, x1, buka, t, tembus=0, panas=0):
    C = ('ff8a3a', 'd8dce8', '3a3f5a', 'd8dce8'); n = 9; y = 96
    for i in range(n):
        c = mix(hx(C[i % 4]), hx('ff3a1a'), panas); g = buka * math.sin(math.pi * i / (n - 1)) * (1 if i > n / 2 else -1); Y = y + i * 16 + (i - n / 2) * buka * 1.2
        for x in range(x0, x1, 4): b = buka * 1.6 * math.sin(math.pi * (x - x0) / (x1 - x0)) * (i - (n - 1) / 2) / n * 2; d.rectangle((x, Y + b, x + 3, Y + b + 9), fill=c); d.line((x, Y + b, x + 3, Y + b), fill=mix(c, WHITE, .5)); d.line((x, Y + b + 10, x + 3, Y + b + 10), fill=OUT)
def a3(im, d, t, u):
    im.paste(gradasi(W, H, (hx('0a1030'), hx('1a2a6a'), hx('4a5ac0')))); lapis(d, 20, 160, 4 + 5 * u + math.sin(t * 6), t)
    for i in range(26): r = random.Random(i); x = 28 + r.random() * 124 + 4 * math.sin(t * 3 + i); y = 106 + (i % 8) * 18 + 3 * math.sin(t * 4 + i * 2); bola(d, x, y, 2 + 3 * ease(t, 9.9 + r.random(), 11 + r.random()), hx('8fe8c0'))
def a4(im, d, t, u):
    p = ease(t, 12.9, 15.6); im.paste(gradasi(W, H, (mix(hx('1a0a1a'), hx('5a0a0a'), p), mix(hx('5a1a3a'), hx('c83a1a'), p), mix(hx('a83a4a'), hx('ffb03a'), p)))); lapis(d, 20, 160, 5, t, 0, p * .8); y = lerp(70, 236, eo2(t, 12.3, 12.75)); d.line((90, 74, 90, y), fill=OUT, width=10); d.line((90, 74, 90, y - 2), fill=hx('e8eef8'), width=6); d.polygon([(85, y - 3), (95, y - 3), (90, y + 8)], fill=hx('e8eef8'))
    if t > 12.7: [kilat(d, 90, 104 + i * 32, 90 + s * (34 + 30 * p), 104 + i * 32 + r.randrange(-12, 12), int(t * 16) + i * 3 + s, YEL, 2) for i in range(4) for s in (-1, 1) for r in (random.Random(int(t * 16) + i),)]
    if p > .4: [api2(d, 24 + i * 26, 262, t, 1.3 * p, i) for i in range(6)]
eo2 = lambda t, a, b: 1 - (1 - min(1, max(0, (t - a) / (b - a))))**3
def a5(im, d, t, u):
    meja(im, d, '5a2430', '7a3440'); putar_tempel(im, hp(14, True, 4), 96, 152, 2 * math.sin(t * 30)); d = ImageDraw.Draw(im); P = [(76, 222), (76, 240), (40, 246), (24, 214), (24, 150)]; d.line(P, fill=OUT, width=8); d.line(P, fill=WHITE, width=4); kotak(d, 68, 214, 84, 226, WHITE); kotak(d, 10, 112, 38, 150, WHITE); [d.rectangle((x, 104, x + 3, 111), fill=hx('b8c4d8')) for x in (16, 28)]; q = (t * 1.5) % 1; k = min(3, int(q * 4)); bola(d, P[4 - k][0], P[4 - k][1], 4, YEL)
def a6(im, d, t, u):
    meja(im, d, '5a2430', '7a3440'); e = ease(t, 17.93, 18.8); y = lerp(96, 176, e * e); putar_tempel(im, hp(13, False, 3), 92, y, 200 * e, .62); d = ImageDraw.Draw(im); d.polygon([(48, 158), (132, 158), (124, 236), (56, 236)], fill=OUT); d.polygon([(50, 160), (130, 160), (122, 234), (58, 234)], fill=hx('4fae7a')); [d.line((62 + i * 14, 166, 65 + i * 12.5, 230), fill=hx('2f7a54'), width=3) for i in range(5)]; kotak(d, 44, 152, 136, 160, hx('6fd09a')); kecil(d, 'SAMPAH', 78, 194, WHITE)
def a7(im, d, t, u):
    meja(im, d, '1f5a4a', '2f8a6a'); off = t > 20.6; putar_tempel(im, hp(13, not off), 78, 152, 0); d = ImageDraw.Draw(im); x = lerp(186, 118, pantul(t, 19.8, 20.3)); tangan2(d, 112 if t > 20.3 and t < 20.8 else x + 6, 112, -1, k=.8); e = ease(t, 20.8, 21.3); kotak(d, 58 - 40 * e, 214 + 20 * e, 74 - 40 * e, 226 + 20 * e, WHITE); d.line((66 - 40 * e, 227 + 20 * e, 50 - 40 * e, 262), fill=WHITE, width=4)
def a8(im, d, t, u):
    im.paste(gradasi(W, H, (hx('3aa0d8'), hx('9fe0f0'), hx('e8fbe8')))); d.rectangle((0, 232, W, H), fill=hx('8a94b0')); d.rectangle((0, 232, W, 234), fill=WHITE); kotak(d, 58, 120, 172, 232, hx('f0c86a')); kotak(d, 58, 104, 172, 124, RED); tulis(im, 'SERVIS HP', 115, 108); kotak(d, 120, 150, 160, 232, hx('6a4a3a')); kotak(d, 68, 150, 110, 190, hx('8fd8ff')); d.line((72, 184, 84, 156), fill=WHITE, width=2); [d.polygon([(58 + i * 19, 124), (77 + i * 19, 124), (77 + i * 19, 136), (58 + i * 19, 136)], fill=(WHITE, RED)[i % 2]) for i in range(6)]; x = lerp(-14, 96, ease(t, 21.68, 23.6)); besar(im, 'JUL', x, 238, 2.5, 'lari' if t < 23.6 else 'diam', int(t * 12)); putar_tempel(im, hp(13, False), x + 22, 206, 8 * math.sin(t * 9), .22)
def a9(im, d, t, u):
    im.paste(gradasi(W, H, (hx('1a0a1a'), hx('6a1a2a'), hx('e85a2a')))); d.rectangle((0, 232, W, H), fill=hx('3a2430')); putar_tempel(im, hp(15, False, 10), 128, 186, 4 * math.sin(t * 40), .7); d = ImageDraw.Draw(im); asap(d, 146, 170, t, hx('8a8494'), 16, 100, 10, .7); besar(im, 'JUL', lerp(90, 34, ease(t, 24, 25.2)), 238, 2.6, 'angkat', int(t * 13)); label(im, '113', 52, 128, YEL)
def a10(im, d, t, u): sinar(im, t, '3a1a8a', 'd85ac8'); konfeti(d, t); putar_tempel(im, hp(12 + round(4 * beat(t))), 96, 150 - 6 * beat(t), 5 * math.sin(t * 4)); besar(im, 'JUL', 34, 258, 2.2, 'angkat', int(t * 6)); besar(im, 'MAR', 146, 258, 2.2, 'angkat', int(t * 6 + 2))
def teks(im, t):
    J = judul; J(im, t, 0, 4.75, 'BATERAI HP KEMBUNG?', 'BAHAYA!', YEL); J(im, t, 4.8, 9.9, 'DITUSUK, BISA', 'TERBAKAR, MELEDAK', RED); J(im, t, 9.9, 12.25, 'KEMBUNG KARENA', 'GAS DI DALAMNYA', hx('8fe8c0')); J(im, t, 12.3, 16.05, 'LAPISAN TERTEMBUS', 'KORSLETING, PANAS!', RED); J(im, t, 16.05, 17.93, 'JANGAN DICAS LAGI', 'WALAU MASIH NYALA', RED); J(im, t, 17.93, 19.8, 'JANGAN DIBUANG', 'KE TEMPAT SAMPAH', RED); J(im, t, 19.8, 21.68, 'MATIKAN HP', 'LEPAS CHARGER', CYAN); J(im, t, 21.68, 24, 'BAWA KE SERVIS', 'GANTI BATERAINYA', CYAN); J(im, t, 24, 25.42, 'MENDESIS, BERASAP?', 'MENJAUH, TELEPON 113', RED); J(im, t, 25.42, 28.1, 'KIRIM KE YANG', 'HP-NYA MULAI GEMUK!', YEL)
    if 2.5 < t < 4.8: silang(im, 122, 158, 20, ease(t, 2.5, 2.9))
    chip(im, t, 2.7, 4.8, 'JANGAN DITUSUK!', 250, RED); chip(im, t, 14.2, 16.05, 'PANAS BERANTAI', 278, YEL)
    for a, x, y in ((16.05, 90, 160), (17.93, 90, 190)): silang(im, x, y, 26, ease(t, a + .9, a + 1.25)) if a <= t < a + 1.87 else None
S = Sains(__file__, [(4.8, a1), (9.9, a2), (12.3, a3), (16.05, a4), (17.93, a5), (19.8, a6), (21.68, a7), (24., a8), (25.42, a9), (28.1, a10)], teks, hentak=(4.8, 12.7), kilas=(4.8, 12.7))
if __name__ == '__main__': S.jalan()
