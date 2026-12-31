"""Botol soda terkocok: jangan langsung dibuka. CO2, inti gelembung, tekanan."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../template/balap8bit'))
from sains import *
SODA, BUIH, MRH = hx('7a2a10'), hx('f4e2c0'), hx('e8302f')
@lru_cache(400)
def botol(n=0, tutup=True, gel=20, isi=1., buih=0, dorong=0):
    """sprite botol 64x130; n = nomor frame gelembung"""
    im, d = kanvas(66, 134); B = [(24, 16), (42, 16), (42, 30), (58, 52), (59, 124), (53, 131), (13, 131), (7, 124), (8, 52), (24, 30)]; d.polygon(B, fill=OUT); I = [(26, 18), (40, 18), (40, 31), (56, 53), (57, 123), (52, 129), (14, 129), (9, 123), (10, 53), (26, 31)]; d.polygon(I, fill=hx('ffd9a8')); y0 = round(129 - 92 * isi)
    m = Image.new('1', im.size); ImageDraw.Draw(m).polygon(I, fill=1); q, e = kanvas(66, 134); e.rectangle((0, y0, 66, 134), fill=SODA); e.rectangle((0, y0, 66, y0 + 2 + buih), fill=BUIH)
    for i in range(gel): r = random.Random(i); k = (n * .018 * r.uniform(.6, 1.6) + r.random()) % 1; x = 11 + r.random() * 44; y = 128 - k * (126 - y0); s = r.choice((1, 1, 2, 2, 3)); e.ellipse((x - s, y - s, x + s, y + s), fill=hx('e0905a'), outline=hx('ffe0b8')) if y > y0 + 2 else None
    im.paste(q, (0, 0), Image.composite(q.split()[3], Image.new('L', im.size), m)); d.rectangle((9, 70, 57, 98), fill=MRH); d.rectangle((9, 70, 57, 72), fill=WHITE); d.rectangle((9, 96, 57, 98), fill=WHITE); p = huruf('SODA', WHITE, 1, MRH); im.paste(p, (33 - p.width // 2, 78), p); d.line((14, 54, 14, 122), fill=WHITE, width=2); d.line((28, 22, 28, 30), fill=WHITE)
    if tutup: kotak(d, 22, 4 - dorong, 44, 16 - dorong, MRH); [d.line((x, 6 - dorong, x, 14 - dorong), fill=mix(MRH, OUT, .3)) for x in range(25, 44, 4)]
    return im
def semprot(d, x, y, t, a, h=130, n=60):
    for i in range(n): r = random.Random(i); k = (t * 1.5 * r.uniform(.8, 1.3) + r.random()) % 1; an = r.uniform(-.5, .5); X = x + math.sin(an) * h * 1.1 * k * a; Y = y - h * a * (1.9 * k - 1.55 * k * k) ; s = r.uniform(2, 6) * (1.1 - .5 * k); d.ellipse((X - s, Y - s, X + s, Y + s), fill=(BUIH, hx('e0a870'), WHITE)[i % 3], outline=hx('a8643a') if i % 4 == 0 else None)
def a1(im, d, t, u):
    dapur(im, d); k = t < 2.0; a = 24 * math.sin(t * 24) if k else 6 * math.sin(t * 40) * .3; y = 150 + (12 * math.sin(t * 24 + 1) if k else 0); besar(im, 'JUN', 138, 214, 2.1, 'angkat' if k else 'diam', int(t * 14)); besar(im, 'FEB', 34, 214, 2.1, 'diam' if t < 3 else 'angkat', int(t * 10)); putar_tempel(im, botol(int(t * 30), gel=44, buih=8), 86, y, a)
    if k: [d.arc((86 - r, y - r, 86 + r, y + r), q, q + 40, fill=WHITE, width=2) for r in (74, 80) for q in (160, 340)]
    if t > 2.0: e = pantul(t, 2.0, 2.5); tangan2(ImageDraw.Draw(im), lerp(190, 98, e), 84, -1, k=.9)
def a2(im, d, t, u):
    dapur(im, d); besar(im, 'JUN', 142, 214, 2.1, 'angkat', int(t * 12), hangus=False); besar(im, 'FEB', 32, 214, 2.1, 'angkat', int(t * 12 + 3)); a = ease(t, 4.8, 5.1); putar_tempel(im, botol(int(t * 60), False, 50, lerp(1, .45, u), 14), 86, 166, 2 * math.sin(t * 40), .74); d = ImageDraw.Draw(im); semprot(d, 86, 126, t, a, lerp(96, 66, u), 110); q = (t - 4.8)
    if q < 1.2: X, Y = 86 + 50 * q, 90 - 170 * q + 150 * q * q; kotak(d, X - 8, Y - 5, X + 8, Y + 5, MRH)
    for i in range(22): r = random.Random(i); k = (t * .9 + r.random()) % 1; X = r.randrange(W); d.line((X, 90 + 150 * k, X, 95 + 150 * k), fill=hx('c8844a'))
    if t > 7.35: return dekat(im, 40, 168, 1.7)
def co2(d, x, y, r, c=hx('5a5a72')):
    for q in (-1, 1): bola(d, x + q * r * 1.35, y, r * .8, hx('ff5a4a'))
    bola(d, x, y, r, c)
def a3(im, d, t, u):
    im.paste(gradasi(W, H, (hx('4a1608'), SODA, hx('c8642a')))); bintik(d, t, hx('ffcf9a'), 50, 80, 320, 30)
    for i in range(9): r = random.Random(i + 3); x = 20 + (i % 3) * 70 + 8 * math.sin(t * 2 + i); y = 118 + (i // 3) * 54 + 7 * math.sin(t * 2.6 + i * 2); e = pantul(t, 9.9 + i * .08, 10.3 + i * .08); co2(d, x, y, 9 * max(.05, e))
def a4(im, d, t, u):
    im.paste(gradasi(W, H, (hx('2a0a14'), hx('8a2a10'), hx('f0803a')))); n = 17
    for i in range(n):
        r = random.Random(i); q = ease(t, 12.3 + r.random() * 1.2, 13.6 + r.random() * 2.2); x = r.randrange(10, 170) + 5 * math.sin(t * 4 + i); y = 262 - ((r.random() + t * .16 * r.uniform(.6, 1.6)) % 1) * 170; s = 2 + 13 * q * r.uniform(.5, 1.1); bola(d, x, y, s, hx('ffd9a0'))
        if s > 11: tulis(im, 'CO2', x + 1, y - 6, hx('8a3a1a'))
def a5(im, d, t, u):
    dapur(im, d, '6a2a5a', '8f3f7a'); p = .5 + .5 * math.sin(t * 9); g = botol(int(t * 40), gel=50, buih=12, dorong=round(2 * p)); putar_tempel(im, g, 90, 148, 1.5 * math.sin(t * 50)); d = ImageDraw.Draw(im)
    for a, b in ((60, 150), (120, 150), (60, 188), (120, 188)): e = -1 if a < 90 else 1; panah(d, a - e * 2, b, a + e * (24 - 12 * u), b, YEL)
def a6(im, d, t, u):
    dapur(im, d, '5a2430', '7a3440'); putar_tempel(im, botol(int(t * 60), False, 50, .8, 12), 118, 140, 58); d = ImageDraw.Draw(im); k = ease(t, 17.93 - 1.88, 16.5); besar(im, 'AGU', 34, 214, 2.3, 'angkat', int(t * 12))
    for i in range(46): r = random.Random(i); q = (t * 2 + r.random()) % 1; X = 74 - 58 * q; Y = 112 + 14 * q * q + r.uniform(-16, 16) * q; s = r.uniform(2, 5); d.ellipse((X - s, Y - s, X + s, Y + s), fill=(BUIH, WHITE)[i % 2])
def a7(im, d, t, u):
    dapur(im, d, '1f5a4a', '2f8a6a'); putar_tempel(im, botol(int(t * 8), gel=max(4, round(40 * (1 - u))), buih=round(10 * (1 - u))), 66, 148, 0); d = ImageDraw.Draw(im); x, y = 134, 146; bola(d, x, y, 28, WHITE); a = (t - 17.93) * 9; d.line((x, y, x + 20 * math.sin(a), y - 20 * math.cos(a)), fill=OUT, width=3); d.line((x, y, x + 12 * math.sin(a / 12), y - 12 * math.cos(a / 12)), fill=RED, width=3); [d.rectangle((x + 23 * math.sin(i * .5236) - 1, y - 23 * math.cos(i * .5236) - 1, x + 23 * math.sin(i * .5236) + 1, y - 23 * math.cos(i * .5236) + 1), fill=OUT) for i in range(12)]
def a8(im, d, t, u):
    dapur(im, d, '1f5a4a', '2f8a6a'); b = botol(int(t * 14), gel=16, buih=3, dorong=round(3 * abs(math.sin(t * 5)))); putar_tempel(im, b, 90, 150, 0); d = ImageDraw.Draw(im); tangan2(d, 104 + 5 * math.sin(t * 5), 86, -1, k=.9)
    for i in range(7): q = (t * 1.3 + i / 7) % 1; X = 76 - 26 * q; Y = 90 - 16 * q + 4 * math.sin(i * 3); d.arc((X - 4, Y - 4, X + 4, Y + 4), 0, 300, fill=WHITE)
    if t > 21.68: return dekat(im, 96, 118, 1.75)
def a9(im, d, t, u):
    sinar(im, t, '1a6a8a', '4ad0c0'); putar_tempel(im, botol(int(t * 20), gel=20, buih=4), 90, 172 - 8 * beat(t), 6 * math.sin(t * 4), .9); besar(im, 'JUN', 32, 250, 2.2, 'angkat', int(t * 6)); besar(im, 'FEB', 148, 250, 2.2, 'angkat', int(t * 6 + 2)); d = ImageDraw.Draw(im); [d.rectangle((x, y, x + 2, y + 2), fill=(YEL, WHITE, RED)[i % 3]) for i in range(30) for r in (random.Random(i),) for x, y in (((r.randrange(W)), 80 + (r.randrange(180) + t * 40) % 180),)]
def teks(im, t):
    J = judul; J(im, t, 0, 4.75, 'BOTOL SODA', 'TERKOCOK?', YEL); J(im, t, 4.8, 9.9, 'LANGSUNG DIBUKA', 'ISINYA MENYEMBUR!', RED); J(im, t, 9.9, 12.25, 'DI DALAMNYA ADA', 'GAS CO2 TERLARUT', CYAN); J(im, t, 12.3, 16.05, 'DIKOCOK = MUNCUL', 'GELEMBUNG KECIL', YEL); J(im, t, 16.05, 17.93, 'JANGAN ARAHKAN', 'KE WAJAH', RED); J(im, t, 17.93, 19.8, 'DIAMKAN DULU', 'GAS LARUT LAGI', CYAN); J(im, t, 19.8, 24, 'BUKA SEDIKIT', 'DEMI SEDIKIT', CYAN); J(im, t, 24, 25.42, 'TEKANAN TURUN', 'PELAN-PELAN', CYAN); J(im, t, 25.42, 28.1, 'KIRIM KE TEMAN', 'YANG SUKA USIL!', YEL)
    if 2.5 < t < 4.8: silang(im, 100, 92, 17, ease(t, 2.5, 2.9))
    chip(im, t, 2.7, 4.8, 'JANGAN DIBUKA DULU!', 240, RED); chip(im, t, 13.6, 16.05, 'JALAN KELUAR GAS', 252, YEL); chip(im, t, 7.5, 9.9, 'BASAH SEMUA', 252, YEL)
    if 16.05 <= t < 17.93: silang(im, 100, 130, 22, ease(t, 16.9, 17.25))
S = Sains(__file__, [(4.8, a1), (9.9, a2), (12.3, a3), (16.05, a4), (17.93, a6), (19.8, a7), (24., a8), (25.42, a5), (28.1, a9)], teks, hentak=(4.8, 5.3), kilas=(4.8,))
if __name__ == '__main__': S.jalan()
