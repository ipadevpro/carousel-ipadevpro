"""Pemutih + pembersih toilet: jangan dicampur. Gas klorin."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../template/balap8bit"))
from sains import *
GAS = hx('b8d83a')
def wadah(tulisan, c, leher=12, tutup='e8302f'):
    im, d = kanvas(60, 104); d.rounded_rectangle((6, 24, 54, 100), 9, fill=OUT); d.rounded_rectangle((8, 26, 52, 98), 8, fill=c); d.rectangle((11, 32, 13, 90), fill=mix(c, WHITE, .5)); kotak(d, 30 - leher, 12, 30 + leher, 25, c); kotak(d, 30 - leher + 2, 2, 30 + leher - 2, 12, hx(tutup)); d.rectangle((8, 50, 52, 74), fill=WHITE)
    for i, q in enumerate(tulisan): kecil(d, q, 30 - len(q) * 2, 54 + i * 8 if len(tulisan) > 1 else 59, OUT)
    return im
BL = wadah(['PEMUTIH'], hx('2f7bff')); AS = wadah(['PEMBERSIH', 'TOILET'], hx('8a4ad8')); CK = wadah(['CUKA'], hx('e8d8a0'), 8); AM = wadah(['AMONIA'], hx('3fb86a'))
def km(im, d, c1='2a5a8a', c2='4a90b8', t=0): dapur(im, d, c1, c2, '5a7a9a', 232); [d.rectangle((0, y, W, y + 1), fill=hx('9fd0e8')) for y in (120,)]; d.rectangle((0, 232, W, H), fill=hx('7f9ab8')); [d.line((x, 232, x + (x - 90) * 1.2, H), fill=hx('5a7494')) for x in range(-60, 260, 24)]; [d.line((0, y, W, y), fill=hx('5a7494')) for y in (240, 254, 276, 306)]
def kloset(d, x=90, y=236):
    kotak(d, x - 34, y - 92, x + 34, y - 52, hx('e8f0ff')); kotak(d, x - 6, y - 88, x + 6, y - 84, hx('b8c4d8')); kotak(d, x - 20, y - 16, x + 20, y, hx('cfdcf2')); d.pieslice((x - 44, y - 82, x + 44, y - 6), 0, 180, fill=OUT); d.pieslice((x - 42, y - 82, x + 42, y - 8), 0, 180, fill=hx('e8f0ff')); d.ellipse((x - 47, y - 56, x + 47, y - 34), fill=OUT); d.ellipse((x - 45, y - 54, x + 45, y - 36), fill=WHITE); d.ellipse((x - 34, y - 51, x + 34, y - 39), fill=hx('4aa8e0')); d.line((x - 30, y - 24, x - 18, y - 14), fill=WHITE, width=2)
def tuang(d, x0, y0, x1, y1, c, t):
    P = [(lerp(x0, x1, k / 8), lerp(y0, y1, (k / 8)**1.8) + 1.2 * math.sin(t * 20 + k)) for k in range(9)]; d.line(P, fill=OUT, width=8); d.line(P, fill=c, width=5); d.line(P, fill=mix(c, WHITE, .5), width=1)
def awan(d, x, y, t, k, n=26):
    for i in range(n): r = random.Random(i); q = (t * .28 * r.uniform(.6, 1.4) + r.random()) % 1; s = (6 + 15 * q) * k; X = x + (r.uniform(-60, 60) * q + 8 * math.sin(t * 1.4 + i)) * k; Y = y - 130 * q * k; d.ellipse((X - s, Y - s, X + s, Y + s), fill=mix(GAS, (hx('5a7a1a'), hx('e8f48a'), GAS)[i % 3], .45))
def a1(im, d, t, u):
    km(im, d); kloset(d); e = pantul(t, 0, .45) if t > 0 else 1; e = max(.55, e); s = 3 * math.sin(t * 7); putar_tempel(im, BL, 34, 130 + s, -62, 1); putar_tempel(im, AS, 146, 130 - s, 62, 1); d = ImageDraw.Draw(im); tuang(d, 74, 116 + s, 80, 190, hx('d8ecff'), t); tuang(d, 106, 116 - s, 100, 190, hx('c890ff'), t + 1)
    if t > 1.2: uapan(d, 90, 186, t, GAS, 7, 50, 16, 4 + 3 * ease(t, 1.2, 4))
def a2(im, d, t, u):
    km(im, d); kloset(d); awan(d, 90, 200, t, ease(t, 4.8, 6.0)); g = 3 * math.sin(t * 26); besar(im, 'APR', 30 + g, 244, 2.3, 'angkat', int(t * 13)); besar(im, 'FEB', 152 - g, 244, 2.3, 'angkat', int(t * 13 + 3))
    if t > 7.35:
        d = ImageDraw.Draw(im); [d.ellipse((34 + i * 5 + (t * 30 + i * 9) % 20, 196 + 5 * math.sin(i), 37 + i * 5 + (t * 30 + i * 9) % 20, 199 + 5 * math.sin(i)), fill=WHITE) for i in range(4)]; return dekat(im, 34, 200, 1.8)
def cl2(d, x, y, r, c=GAS): bola(d, x - r * .8, y, r, c); bola(d, x + r * .8, y, r, c)
def a3(im, d, t, u):
    im.paste(gradasi(W, H, (hx('0a2a2a'), hx('1a4a3a'), hx('5a7a2a')))); bintik(d, t, GAS, 40, 80, 310, 16); e = ease(t, 10.1, 11.0); x = lerp(30, 74, e)
    if e < .98: bola(d, x, 150, 22, hx('2f7bff')); tulis(im, 'CLO', x, 145); bola(d, 180 - x, 150, 22, hx('a85af0')); tulis(im, 'ASAM', 180 - x, 145)
    else: bintang(d, 90, 150, 60 * max(0, 1 - (t - 11) * 2.2) + 1, WHITE) if t < 11.4 else None; k = max(1, 24 * pantul(t, 11.0, 11.35)); bola(d, 72, 150, k, GAS); bola(d, 108, 150, k, GAS); tulis(im, 'CL', 72, 145); tulis(im, 'CL', 108, 145)
    tulis(im, '+', 90, 146) if e < .5 else None
def a4(im, d, t, u):
    im.paste(gradasi(W, H, (hx('14142a'), hx('1a2a3a'), hx('2a3a3a')))); k = 1 + .015 * math.sin(t * 9); kotak(d, 18, 88, 162, 262, hx('4a90b8')); [d.line((x, 88, x, 262), fill=hx('5fa8d0')) for x in range(30, 162, 16)]; [d.line((18, y, 162, y), fill=hx('5fa8d0')) for y in range(100, 262, 16)]; kotak(d, 122, 170, 156, 262, hx('8a5a3a')); d.rectangle((127, 214, 130, 218), fill=YEL)
    n = round(12 + 58 * ease(t, 12.3, 15.6))
    for i in range(n): r = random.Random(i); x = 28 + r.random() * 124 + 5 * math.sin(t * 2 + i); y = 254 - r.random() * lerp(30, 155, ease(t, 12.3, 15.6)) + 4 * math.sin(t * 2.6 + i * 2); cl2(d, x, y, 4 + i % 3)
    besar(im, 'APR', 72, 262, 2.2, 'angkat', int(t * 13))
def campur(im, d, t, B, u):
    dapur(im, d, '5a2430', '7a3440', '8a5a4a'); putar_tempel(im, BL, 44, 150 + 4 * math.sin(t * 7), 8 * math.sin(t * 5)); putar_tempel(im, B, 136, 150 - 4 * math.sin(t * 7), -8 * math.sin(t * 5)); d = ImageDraw.Draw(im); tulis(im, '+', 90, 138, YEL, 3); uapan(d, 90, 128, t, GAS, 6, 44, 14, 5)
def a5(im, d, t, u): campur(im, d, t, CK, u)
def a6(im, d, t, u): campur(im, d, t, AM, u)
def a7(im, d, t, u):
    km(im, d); kotak(d, 104, 96, 164, 236, hx('5a3a2a')); kotak(d, 110, 102, 158, 236, hx('bfeaff')); d.polygon([(110, 236), (158, 236), (158, 200), (134, 188), (110, 204)], fill=hx('6fc46a')); bola(d, 144, 122, 9, YEL); awan(d, 20, 236, t, .8, 20); x = lerp(30, 134, ease(t, 19.8, 21.5)); besar(im, 'APR', x, 240, 2.5, 'lari', int(t * 17))
def a8(im, d, t, u):
    im.paste(gradasi(W, H, (hx('2f8ad8'), hx('8fd8ff'), hx('d8f8ff')))); [(d.ellipse((X, y, X + 46, y + 18), fill=WHITE), d.ellipse((X + 10, y - 9, X + 34, y + 12), fill=WHITE)) for i, y in ((0, 96), (1, 128), (2, 108)) for X in (round((i * 74 + t * 9) % 240) - 50,)]; d.rectangle((0, 236, W, H), fill=hx('4fae5a')); d.rectangle((0, 236, W, 238), fill=hx('a8e87a')); [d.line((x, 250 + x * 7 % 50, x + 2, 246 + x * 7 % 50), fill=hx('8fd86a')) for x in range(4, W, 11)]
    kotak(d, 0, 132, 40, 236, hx('e8d0a0')); kotak(d, 8, 158, 32, 236, hx('5a3a2a')); q = 1 + .06 * math.sin(t * 4); besar(im, 'APR', 82, 242, 2.6 * q, 'angkat', 0); besar(im, 'FEB', 142, 242, 2.6 * (2 - q), 'angkat', 1); d = ImageDraw.Draw(im); [d.arc((82 + 24 + k * 5, 176 - k * 4, 104 + 14 + k * 5, 188 - k * 4), 200 + t * 90 % 60, 330, fill=WHITE) for k in range(3)]
def a9(im, d, t, u):
    im.paste(gradasi(W, H, (hx('1a0a2a'), hx('5a1a3a'), hx('c83a4a')))); d.rectangle((0, 226, W, H), fill=hx('3a2a3a')); [d.rectangle((x - round(t * 90) % 40, 262, x + 22 - round(t * 90) % 40, 266), fill=WHITE) for x in range(0, 240, 40)]; x = 90 + 2 * math.sin(t * 30); kotak(d, x - 62, 150, x + 28, 218, WHITE); kotak(d, x + 28, 170, x + 62, 218, WHITE); kotak(d, x + 34, 176, x + 56, 194, hx('8fd8ff')); d.rectangle((x - 62, 192, x + 62, 198), fill=RED); d.rectangle((x - 26, 158, x - 18, 186), fill=RED); d.rectangle((x - 36, 168, x - 8, 176), fill=RED); kotak(d, x - 4, 140, x + 14, 149, (hx('ff4a4a'), hx('4a8aff'))[int(t * 8) % 2])
    for q in (-38, 36): bola(d, x + q, 220, 13, hx('2a2a3a')); bola(d, x + q, 220, 5, hx('c8c8d8'))
def a10(im, d, t, u):
    sinar(im, t, '1a3a8a', '4ac0d8'); konfeti(d, t); j = 8 * beat(t); putar_tempel(im, BL, 46, 150 - j, 8 * math.sin(t * 5)); putar_tempel(im, AS, 134, 150 - j, -8 * math.sin(t * 5)); d = ImageDraw.Draw(im); kotak(d, 86, 96, 93, 206, YEL); besar(im, 'APR', 54, 262, 2.2, 'angkat', int(t * 6)); besar(im, 'FEB', 126, 262, 2.2, 'angkat', int(t * 6 + 2))
def teks(im, t):
    J = judul; J(im, t, 0, 4.75, 'PEMUTIH + PEMBERSIH', 'TOILET DICAMPUR?', YEL); J(im, t, 4.8, 7.35, 'KELUAR GAS BERACUN', 'NAMANYA KLORIN', GAS); J(im, t, 7.35, 9.9, 'MATA PERIH, BATUK', 'BISA SESAK NAPAS', RED); J(im, t, 9.9, 12.25, 'PEMUTIH KETEMU ASAM', 'LAHIR GAS KLORIN', GAS); J(im, t, 12.3, 16.05, 'RUANG TERTUTUP', 'GASNYA TERKUMPUL', RED); J(im, t, 16.05, 17.93, 'PEMUTIH + CUKA', 'JUGA JANGAN', RED); J(im, t, 17.93, 19.8, 'PEMUTIH + AMONIA', 'JUGA JANGAN', RED)
    J(im, t, 19.8, 21.68, 'TELANJUR?', 'SEGERA KELUAR', CYAN); J(im, t, 21.68, 24, 'HIRUP UDARA SEGAR', 'JAUH DARI GASNYA', CYAN); J(im, t, 24, 25.42, 'SESAK, NYERI DADA?', 'KE IGD ATAU 119', RED); J(im, t, 25.42, 28.1, 'KIRIM KE YANG LAGI', 'BERSIH-BERSIH RUMAH!', YEL)
    if 2.5 < t < 4.8: silang(im, 90, 150, 30, ease(t, 2.5, 2.9))
    chip(im, t, 2.7, 4.8, 'JANGAN DICAMPUR!', 258, RED); chip(im, t, 21.0, 24, 'JANGAN KEMBALI DULU', 268, CYAN)
    for a in (16.05, 17.93): silang(im, 90, 150, 26, ease(t, a + .8, a + 1.15)) if a <= t < a + 1.87 else None
S = Sains(__file__, [(4.8, a1), (9.9, a2), (12.3, a3), (16.05, a4), (17.93, a5), (19.8, a6), (21.68, a7), (24., a8), (25.42, a9), (28.1, a10)], teks, hentak=(4.8, 11.0, 12.3), kilas=(11.0,))
if __name__ == '__main__': S.jalan()
