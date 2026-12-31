"""Botol kaca penuh air di freezer: pecah. Air memuai saat membeku."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../template/balap8bit"))
from sains import *
AIR, ES = hx('3a9ae8'), hx('d0f4ff'); POLI = [(22, 8), (40, 8), (40, 28), (54, 46), (54, 122), (48, 128), (14, 128), (8, 122), (8, 46), (22, 28)]
@lru_cache(300)
def botol(beku=0., retak=0, isi=1., tutup=True, atas=0., plastik=False):
    """beku 0-1 dari seluruh sisi; atas = tebal es di permukaan; retak 0-3"""
    im, d = kanvas(62, 134); P = Image.new('1', im.size); ImageDraw.Draw(P).polygon(POLI, fill=1); q, e = kanvas(62, 134); e.rectangle((0, 0, 62, 134), fill=hx('eafaff') if not plastik else hx('d8f0e0')); y0 = round(128 - 112 * isi); e.rectangle((0, y0, 62, 134), fill=AIR)
    if beku: k = beku * 24; e.rectangle((0, y0, 62, 134), fill=ES); e.polygon([(8 + k, 50 + k * .8), (31, 46 + k), (54 - k, 50 + k * .8), (54 - k, 122 - k), (8 + k, 122 - k)], fill=AIR) if beku < .95 else None
    if atas: e.rectangle((0, y0, 62, y0 + atas), fill=ES)
    if beku or atas: r = random.Random(2); [e.line((x, y, x + r.randrange(-6, 7), y + r.randrange(3, 9)), fill=WHITE) for _ in range(18) for x, y in ((r.randrange(8, 54), r.randrange(y0, 126)),) if q.getpixel((x, y))[:3] == ES]
    im.paste(q, (0, 0), P); d.line(POLI + POLI[:1], fill=OUT, width=3); d.line((13, 50, 13, 118), fill=WHITE, width=2); r = random.Random(7)
    for i in range(retak * 3): x, y = r.randrange(14, 48), r.randrange(50, 116); d.line([(x, y), (max(11, min(50, x + r.randrange(-12, 13))), y + r.randrange(4, 9)), (max(11, min(50, x + r.randrange(-16, 17))), min(124, y + r.randrange(10, 20)))], fill=OUT, width=2)
    if tutup: kotak(d, 20, 1, 42, 10, hx('2f7bff'))
    return im
def freezer(im, d, t):
    im.paste(gradasi(W, H, (hx('8fc8e8'), hx('bfe8f8'), hx('e8fbff')))); [d.rectangle((0, y, W, y + 5), fill=hx('7fb0d0')) or d.line((0, y, W, y), fill=WHITE) for y in (222,)]
    for x in range(-6, W, 15): d.line((x, 228, x, H), fill=hx('8fbcd8'), width=2)
    for i in range(14): x = i * 14 - 4; h = 8 + i * 7 % 15; d.polygon([(x, 72), (x + 11, 72), (x + 5, 78 + h)], fill=WHITE, outline=hx('9fd0e8'))
    kotak(d, 4, 172, 38, 222, hx('ff9a6a')); kecil(d, 'BAKSO', 11, 194, OUT); kotak(d, 144, 184, 176, 222, hx('6fc46a')); kecil(d, 'SAYUR', 150, 200, OUT); bintik(d, t, WHITE, 40, 74, 222, -9)
def pecah(im, x, y, t, t0):
    d = ImageDraw.Draw(im); q = t - t0
    for i in range(34): r = random.Random(i); a = r.uniform(0, 6.28); v = r.uniform(30, 120); X = x + math.cos(a) * v * q; Y = min(214 + i % 9, y + math.sin(a) * v * q - 40 * q + 160 * q * q); s = r.uniform(4, 10); an = a + q * 7 * (Y < 213); P = [(X + s * math.cos(an + k), Y + s * .8 * math.sin(an + k)) for k in (0, 2.2, 3.9)]; d.polygon(P, fill=(ES, hx('eafaff'), hx('9fd8f0'))[i % 3], outline=OUT)
def a1(im, d, t, u):
    freezer(im, d, t); e = pantul(t, 0, .7) if t > .02 else .3; x = lerp(190, 90, max(.3, e)); putar_tempel(im, botol(), x, 158, 4 * math.sin(t * 9) * (t < 1)); d = ImageDraw.Draw(im)
    if t < 1.8: tangan2(d, x + 24 + 80 * ease(t, 1.0, 1.7), 150, -1, k=.9)
    besar(im, 'JAN', 28, 172, 1.5, 'angkat' if int(t * 2) % 2 else 'diam', int(t * 18))
def a2(im, d, t, u):
    freezer(im, d, t); k = ease(t, 4.8, 8.2)
    if t < 8.4:
        s = 1 + .07 * k + .012 * math.sin(t * 30) * k; putar_tempel(im, botol(round(k, 2), int(3.2 * ease(t, 7, 8.4))), 78, 158, 1.2 * math.sin(t * 40) * (t > 7), s); d = ImageDraw.Draw(im); kotak(d, 132, 92, 146, 212, hx('2a4a6a')); h = 100 + 9 * k * 1.9; d.rectangle((133, 212 - h, 145, 211), fill=AIR); [d.line((133, y, 137, y), fill=WHITE) for y in range(102, 212, 10)]; tulis(im, '+%d%%' % round(9 * k), 146, 78 + 0, YEL)
    else: pecah(im, 78, 158, t, 8.4)
def a3(im, d, t, u):
    im.paste(gradasi(W, H, (hx('0a1a4a'), hx('1f5aa8'), hx('6fc0f0')))); e = ease(t, 10.3, 11.4); k = 0
    for j in range(5):
        for i in range(5):
            for q in (0, 1):
                hxa = 24 + i * 41.5 + (j % 2) * 20.75; hy = 92 + j * 36 + q * 24 * 1.0; r = random.Random(k); k += 1; lx, ly = 90 + r.uniform(-62, 62), 190 + r.uniform(-52, 52); x = lerp(lx + 5 * math.sin(t * 5 + k), hxa, e); y = lerp(ly + 5 * math.cos(t * 4 + k), hy, e)
                if x > W + 10: continue
                for a in (2.4, .74): bola(d, x + 7 * math.cos(a + (1 - e) * t * 2), y + 7 * math.sin(a + (1 - e) * t * 2), 3, WHITE)
                bola(d, x, y, 6, RED)
def a4(im, d, t, u):
    im.paste(gradasi(W, H, (hx('0a1a3a'), hx('143a6a'), hx('2a6a9a')))); bintik(d, t, WHITE, 26); k = ease(t, 12.3, 13.4); p = ease(t, 13.4, 15.4); q = round(6 + 34 * k); s = 1.5 + .05 * p * (1 + .4 * math.sin(t * 30))
    putar_tempel(im, botol(0., int(3 * ease(t, 14.4, 15.6)), 1., False, q), 90, 176, 0, s); d = ImageDraw.Draw(im); y = 200
    if p > .05:
        w = 4 * math.sin(t * 14)
        for dx, dy in ((-1, 0), (1, 0), (-1, 1), (1, 1)): x0 = 90 + dx * 8; panah(d, x0, y + dy * 34 - 12, x0 + dx * (16 + w), y + dy * 34 - 12, YEL)
    label(im, 'ES', 90, 104, CYAN); label(im, 'AIR', 90, 180 + 26, WHITE) if p < .05 else None
def a5(im, d, t, u):
    freezer(im, d, t); q = t - 16.05
    B, e = kanvas(44, 110); e.polygon([(15, 4), (29, 4), (29, 30), (40, 48), (40, 102), (36, 106), (8, 106), (4, 102), (4, 48), (15, 30)], fill=OUT); e.polygon([(17, 6), (27, 6), (27, 31), (38, 49), (38, 101), (35, 104), (9, 104), (6, 101), (6, 49), (17, 31)], fill=hx('7a2a10')); e.rectangle((6, 60, 38, 80), fill=RED); kecil(e, 'SODA', 15, 68, WHITE); kotak(e, 14, 1, 30, 7, YEL)
    if q < .9: putar_tempel(im, B, 90, 166, 1.5 * math.sin(t * 50), 1 + .05 * q)
    else: pecah(im, 90, 166, t, 16.95); d = ImageDraw.Draw(im); uapan(d, 90, 200, t, hx('e8c8a0'), 8, 60, 30, 7)
def a6(im, d, t, u):
    im.paste(gradasi(W, H, (hx('5ac0f0'), hx('bfe8ff'), hx('e8fbff')))); y = 150 + 3 * math.sin(t * 2.5); a = 4 * math.sin(t * 1.6); d.polygon([(34, y + 6), (52, y - 34), (72, y - 22), (94, y - 58), (120, y - 24), (146, y + 6), (160, y + 40), (120, y + 104), (76, y + 112), (28, y + 60)], fill=ES, outline=OUT); d.polygon([(94, y - 58), (120, y - 24), (146, y + 6), (108, y + 6)], fill=hx('9fd8f0')); d.polygon([(52, y - 34), (72, y - 22), (60, y + 6), (34, y + 6)], fill=WHITE); L = Image.new('RGB', im.size, hx('1f6ab8')); im.paste(Image.blend(im, L, .55).crop((0, 158, W, H)), (0, 158)); d = ImageDraw.Draw(im); [d.line((x, 158 + 2 * math.sin(x * .12 + t * 3), x + 3, 158 + 2 * math.sin(x * .12 + t * 3)), fill=WHITE, width=2) for x in range(0, W, 3)]; besar(im, 'DES', 74, y - 18, 1.6, 'angkat', int(t * 6))
def a7(im, d, t, u): freezer(im, d, t); e = pantul(t, 19.8, 20.3); putar_tempel(im, botol(0., 0, .72, True, 0, True), 90, lerp(20, 158, e), 0); d = ImageDraw.Draw(im); y = 176; kotak(d, 66, y - 9, 114, y + 9, hx('4fc46a')); tulis(im, 'AMAN', 90, y - 6) if e > .9 else None
def a8(im, d, t, u):
    freezer(im, d, t); k = ease(t, 21.9, 23.4); putar_tempel(im, botol(round(k, 2), 0, .72 + .08 * k, True, 0, True), 78, 158, 0); d = ImageDraw.Draw(im); y1 = 91 + 128 - 112 * (.72 + .08 * k); [d.line(P, fill=c, width=w) for c, w in ((OUT, 6), (YEL, 2)) for P in (((112, 96), (122, 96), (122, y1), (112, y1)),)]; label(im, 'RUANG', 149, (96 + y1) / 2 - 4, YEL)
def a9(im, d, t, u): freezer(im, d, t); pecah(im, 90, 158, 18.5, 17.6); besar(im, 'JAN', 90, 222, 2.6, 'angkat', int(t * 12)); d = ImageDraw.Draw(im)
def a10(im, d, t, u): sinar(im, t, '0f3a8a', '6fd0ff'); konfeti(d, t); putar_tempel(im, botol(1., 0, .8), 90, 168 - 8 * beat(t), 6 * math.sin(t * 4)); besar(im, 'JAN', 32, 254, 2.2, 'angkat', int(t * 6)); besar(im, 'DES', 148, 254, 2.2, 'angkat', int(t * 6 + 2))
def teks(im, t):
    J = judul; J(im, t, 0, 4.75, 'BOTOL KACA PENUH AIR', 'MASUK FREEZER?', YEL); J(im, t, 4.8, 9.9, 'AIR JADI ES', 'VOLUMENYA NAIK 9%', CYAN); J(im, t, 9.9, 12.25, 'MOLEKULNYA BERBARIS', 'ADA RONGGA KOSONG', CYAN); J(im, t, 12.3, 16.05, 'PERMUKAAN BEKU DULU', 'AIR TERJEBAK!', RED); J(im, t, 16.05, 17.93, 'SODA BOTOL KACA', 'JUGA BISA PECAH', RED); J(im, t, 17.93, 19.8, 'KARENA MEMUAI JUGA', 'ES BISA MENGAPUNG', CYAN); J(im, t, 19.8, 21.68, 'PAKAI WADAH', 'TAHAN BEKU', CYAN); J(im, t, 21.68, 24, 'JANGAN DIISI PENUH', 'SISAKAN RUANG', CYAN); J(im, t, 24, 25.42, 'TELANJUR PECAH?', 'AWAS SERPIHANNYA', RED); J(im, t, 25.42, 28.1, 'KIRIM KE YANG SUKA', 'LUPA BOTOL DI KULKAS', YEL)
    if 2.5 < t < 4.8: silang(im, 90, 158, 28, ease(t, 2.5, 2.9))
    chip(im, t, 2.7, 4.8, 'JANGAN!', 246, RED); chip(im, t, 14.2, 16.05, 'MENDORONG KACA', 278, YEL)
S = Sains(__file__, [(4.8, a1), (9.9, a2), (12.3, a3), (16.05, a4), (17.93, a5), (19.8, a6), (21.68, a7), (24., a8), (25.42, a9), (28.1, a10)], teks, hentak=(8.4, 12.3, 16.95), kilas=(8.4, 16.95))
if __name__ == '__main__': S.jalan()
