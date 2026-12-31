"""Mesin seri 8-BIT SAINS (2D, kisi 180x320): adegan.py episode: from sains import *; S = Sains(__file__, ADEGAN, TEKS, hentak=[detik]); if __name__ == '__main__': S.jalan()
ADEGAN = [(detik akhir, fungsi(im, d, t, u))]; u = kemajuan adegan 0-1. TEKS(im, t) menggambar judul/chip. Batas adegan: 4.8 | 9.9 | 12.3 | 16.05 | 17.93 | 19.8 | 21.68 | 24 | 25.42 | 28"""
from balap import *
ORANG = 'JUN'
def beat(t): return math.exp(-7 * (((t - 12.3) / .46875) % 1)) if 4.8 <= t < 27.3 and not 23.5 < t < 25.4 else 0
class Sains:
    def __init__(s, berkas, adegan, teks, hentak=(), kilas=()): s.ep = os.path.dirname(os.path.abspath(berkas)); s.A = adegan; s.T = teks; s.h = hentak; s.k = kilas; s.awal = None
    def frame(s, t):
        t0 = 0
        for t1, f in s.A:
            if t < t1: break
            t0 = t1
        im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); r = f(im, d, t, (t - t0) / (min(t1, 28) - t0)); im = r or im
        z = 1 + .035 * beat(t) + .10 * max(0, 1 - (t - t0) / .16) * (t > .2)      # denyut mengikuti musik + dorongan saat ganti adegan
        if z > 1.004: w, h = W / z, H / z; im = im.resize((W, H), 0, ((W - w) / 2, (170 - 170 / z), (W + w) / 2, (170 - 170 / z) + h))
        im = guncang(im, t, s.h, 5, .5)
        for q in s.k:
            if 0 <= t - q < .07: im = Image.blend(im, Image.new('RGB', im.size, (255, 255, 255)), .7)
        s.T(im, t)
        if t > DUR - .33 and s.awal is None: s.awal = 1; s.awal = s.frame(0.)
        return sambung(im, s.awal, t) if s.awal not in (None, 1) else im
    def jalan(s): jalankan(s.frame, s.ep)
# ---- latar
def dapur(im, d, c1='1f6a72', c2='2f8f93', meja='c8703a', ym=214, geser=0, n=8):
    a, b = hx(c1), hx(c2); im.paste(gradasi(W, H, (mix(a, OUT, .45), a, b), n)); w = 20
    for y in range(10, ym, w):
        for x in range(-w, W + w, w): X = x + (y // w % 2) * 10 - geser % 20; d.rectangle((X + 1, y + 1, X + w - 2, y + w - 2), outline=mix(b, WHITE, .10)); d.line((X + 2, y + 2, X + 7, y + 2), fill=mix(b, WHITE, .28))
    m = hx(meja); d.rectangle((0, ym, W, H), fill=mix(m, OUT, .35)); d.rectangle((0, ym, W, ym + 12), fill=m); d.rectangle((0, ym, W, ym + 1), fill=mix(m, WHITE, .5)); d.line((0, ym + 13, W, ym + 13), fill=OUT)
    for i in range(7): x = i * 30 - 6; d.rectangle((x, ym + 22, x + 25, H), fill=mix(m, OUT, .22)); d.line((x, ym + 22, x + 25, ym + 22), fill=mix(m, WHITE, .2)); d.rectangle((x + 10, ym + 32, x + 15, ym + 34), fill=YEL)
def sinar(im, t, c1, c2, cy=150, n=12, v=.4):
    y, x = np.mgrid[0:H, 0:W]; a = (np.arctan2(y - cy, x - 90) * n / (2 * math.pi) + t * v) % 1 < .5; im.paste(Image.fromarray(np.where(a[..., None], np.array(gradasi(W, H, (hx(c1), hx(c2)))), np.array(gradasi(W, H, (mix(hx(c1), OUT, .25), mix(hx(c2), OUT, .2))))).astype(np.uint8)))
def bintik(d, t, c, n=30, y0=80, y1=250, v=8, seed=1):
    for i in range(n): r = random.Random(i + seed * 99); x = (r.randrange(W) + 6 * math.sin(t * r.uniform(.5, 1.5) + i)) % W; y = y1 - (r.randrange(y1 - y0) + t * v * r.uniform(.5, 1.5)) % (y1 - y0); d.point((x, y), c)
# ---- benda
def besar(im, b, x, y, k, pose='diam', f=0, putar=0, jepit=1., **a):
    """orang diperbesar k kali; y = tapak"""
    p = orang(b, pose, f, **a); p = p.resize((round(30 * k * jepit), round(34 * k / jepit)), 0)
    if putar: p = p.rotate(putar, Image.NEAREST, expand=False, center=(p.width / 2, p.height * .6))
    im.paste(p, (round(x - p.width / 2), round(y - p.height * .885)), p)
def putar_tempel(im, src, x, y, a, k=1):
    """tempel gambar RGBA berputar di titik tengah (x, y)"""
    p = src.resize((round(src.width * k), round(src.height * k)), 0) if k != 1 else src; p = p.rotate(a, Image.NEAREST, expand=True); im.paste(p, (round(x - p.width / 2), round(y - p.height / 2)), p)
def kanvas(w, h): im = Image.new('RGBA', (w, h)); return im, ImageDraw.Draw(im)
def tangan2(d, x, y, arah=-1, c=(238, 168, 120), lengan=(47, 123, 255), k=1.):
    """tangan samping; ujung jari di (x, y), lengan memanjang ke arah berlawanan"""
    e = -arah; q = lambda a, b: (x + e * a * k, y + b * k)
    for P, w in (((q(0, 0), q(12, 2)), 5), ((q(2, 5), q(13, 6)), 5), ((q(4, 10), q(14, 9)), 5)): d.line(P, fill=OUT, width=round((w + 3) * k)); d.line(P, fill=c, width=round(w * k))
    kx = sorted((q(11, 0)[0], q(30, 0)[0])); kotak(d, kx[0], q(0, -4)[1], kx[1], q(0, 14)[1], c, False); a, b = sorted((q(30, 0)[0], q(120, 0)[0])); kotak(d, a, q(0, -7)[1], b, q(0, 17)[1], lengan)
def uapan(d, x, y, t, c, n=8, tinggi=60, lebar=14, r=6, v=.6):
    for i in range(n): q = (t * v + i / n) % 1; s = r * (.4 + q); X = x + lebar * q * math.sin(i * 2.3 + t * 1.4); Y = y - tinggi * q; d.ellipse((X - s, Y - s, X + s, Y + s), fill=mix(c, WHITE, .25 * (1 - q)))
def panah(d, x0, y0, x1, y1, c, w=3):
    a = math.atan2(y1 - y0, x1 - x0); P = lambda r, q: (x1 + r * math.cos(a + q), y1 + r * math.sin(a + q)); d.line((x0, y0, x1, y1), fill=OUT, width=w + 3); d.polygon([P(4, 0), P(12, 2.5), P(12, -2.5)], fill=OUT); d.line((x0, y0, x1, y1), fill=c, width=w); d.polygon([P(1, 0), P(9, 2.55), P(9, -2.55)], fill=c)
def label(im, s, x, y, c=WHITE): d = ImageDraw.Draw(im); w = len(s) * 8; d.rectangle((x - w / 2 - 4, y - 3, x + w / 2 + 2, y + 10), fill=OUT, outline=c); tulis(im, s, x, y - 2, c)
def dekat(im, x, y, k):
    """potong ke jarak dekat di (x, y), perbesaran k"""
    w, h = W / k, H / k; x0 = min(max(x - w / 2, 0), W - w); y0 = min(max(y - h * .5, 0), H - h); return im.resize((W, H), 0, (x0, y0, x0 + w, y0 + h))
def api2(d, x, y, t, k=1., seed=0):
    for c, s in (('d8301a', 1.), ('ff8a2a', .72), ('ffe07a', .42)):
        for i in (-1, 1, 0): h = 30 * k * s * (1 + .2 * math.sin(t * 13 + i * 2 + seed)) * (1 if i == 0 else .66); w = 9 * k * s; X = x + i * 9 * k; d.polygon([(X - w, y), (X - w * .8, y - h * .45), (X + 3 * math.sin(t * 9 + i), y - h), (X + w * .8, y - h * .45), (X + w, y)], fill=hx(c))
def asap(d, x, y, t, c, n=14, tinggi=110, r=9, v=.45):
    for i in range(n): q = (t * v + i / n) % 1; s = r * (.5 + 1.5 * q); X = x + 22 * q * math.sin(i * 2.4 + t); Y = y - tinggi * q; d.ellipse((X - s, Y - s, X + s, Y + s), fill=mix(c, OUT, .25 * (i % 3)))
def konfeti(d, t, n=34):
    for i in range(n): r = random.Random(i); x = r.randrange(W); y = 78 + (r.randrange(190) + t * r.uniform(30, 60)) % 190; d.rectangle((x, y, x + 1 + i % 2, y + 2), fill=list(WARNA.values())[i % 12])
