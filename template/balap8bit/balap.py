"""Mesin seri BALAPAN BULAN LAHIR (pixel art 2D, kisi 180x320, 1 piksel = 6x6). Dipakai <episode>/arena.py: from balap import *
python3 arena.py cek "t1 t2 ..." -> cek.png   |   python3 arena.py video -> video.mp4 (perlu musik.wav dari musik.py)
Karakter digambar kode sendiri; arena, urutan keluar, dan pemenang ada di arena.py."""
import math, os, random, subprocess, sys
from functools import lru_cache
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); W, H, FPS, DUR, GY = 180, 320, 30, 28, 206      # GY = garis tanah
FONT = ImageFont.truetype(os.path.join(HERE, '../reel8bit/font/ps2p.ttf'), 8)
BULAN = ['JAN', 'FEB', 'MAR', 'APR', 'MEI', 'JUN', 'JUL', 'AGU', 'SEP', 'OKT', 'NOV', 'DES']
hx = lambda s: tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))
WARNA = dict(zip(BULAN, map(hx, ('4fc3ff', 'ff7ac8', 'ff4d4d', '58e08a', 'ffd23f', 'ff9a3c', 'a56bff', 'c8f04a', '2f7bff', 'b5734a', '20c9b7', 'f2f2ff'))))
OUT, WHITE, YEL, RED, CYAN = hx('180c22'), hx('fff8e8'), hx('ffd75e'), hx('ff5454'), hx('8df0dc')
BY = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16.
lerp = lambda a, b, k: a + (b - a) * k
def ease(t, a, b): k = min(1, max(0, (t - a) / (b - a))); return k * k * (3 - 2 * k)
def mix(a, b, k): return tuple(int(lerp(x, y, k)) for x, y in zip(a, b))
def kunci(t, K):
    """interpolasi halus K = [(waktu, nilai), ...]"""
    if t <= K[0][0]: return K[0][1]
    for (a, x), (b, y) in zip(K, K[1:]):
        if t < b: return lerp(x, y, ease(t, a, b))
    return K[-1][1]
@lru_cache(64)
def gradasi(w, h, cols, n=9):
    """gradasi dither Bayer dengan n tingkat warna"""
    y = np.linspace(0, 1, h)[:, None].repeat(w, 1); b = np.tile(BY, (h // 4 + 1, w // 4 + 1))[:h, :w]; q = np.floor(y * (n - 1) + b).clip(0, n - 1) / (n - 1); p = np.linspace(0, 1, len(cols))
    return Image.fromarray(np.stack([np.interp(q, p, [c[i] for c in cols]) for i in range(3)], -1).astype(np.uint8))
# ---- huruf
KECIL = {k: v.split() for k, v in dict(A='010 101 111 101 101', B='110 101 110 101 110', C='011 100 100 100 011', D='110 101 101 101 110', E='111 100 110 100 111', F='111 100 110 100 100', G='011 100 101 101 011', I='111 010 010 010 111', J='001 001 001 101 010', K='101 101 110 101 101', L='100 100 100 100 111', M='101 111 111 101 101', N='110 101 101 101 101', O='010 101 101 101 010', P='110 101 110 100 100', R='110 101 110 101 101', S='011 100 010 001 110', T='111 010 010 010 010', U='101 101 101 101 111', V='101 101 101 101 010', H='101 101 111 101 101', W='101 101 111 111 101', X='101 101 010 101 101', Y='101 101 010 010 010', Z='111 001 010 100 111', Q='010 101 101 110 011', **{'0': '111 101 101 101 111', '1': '010 110 010 010 111', '2': '110 001 010 100 111', '3': '110 001 010 001 110', '4': '101 101 111 001 001', '5': '111 100 110 001 110', '6': '011 100 111 101 111', '7': '111 001 010 010 010', '8': '111 101 111 101 111', '9': '111 101 111 001 110', '!': '010 010 010 000 010', ' ': '000 000 000 000 000', '-': '000 000 111 000 000', '%': '101 001 010 100 101', '+': '000 010 111 010 000'}).items()}
def kecil(d, s, x, y, c):
    for i, h in enumerate(s):
        for r, b in enumerate(KECIL[h]):
            for q, v in enumerate(b):
                if v == '1': d.point((x + i * 4 + q, y + r), c)
@lru_cache(2000)
def huruf(s, c, sc=1, tepi=OUT):
    m = Image.new('1', (int(FONT.getlength(s)) + 2, 10)); ImageDraw.Draw(m).text((1, 1), s, font=FONT, fill=1); a = np.pad(np.array(m).repeat(sc, 0).repeat(sc, 1), 2); o = np.zeros_like(a)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1): o |= np.roll(a, (dy, dx), (0, 1))
    if sc > 1: o |= np.roll(o, 2, 0)
    r = np.zeros(a.shape + (4,), np.uint8); r[o] = tepi + (255,); r[a] = c + (255,); return Image.fromarray(r, 'RGBA')
def tulis(im, s, x, y, c=WHITE, sc=1): p = huruf(s, c, sc); im.paste(p, (round(x - p.width / 2), round(y)), p)
def judul(im, t, a, b, s1, s2, c=YEL):
    """pita judul 2 baris, maks 21 huruf per baris"""
    assert max(len(s1), len(s2)) <= 21, 'KEPANJANGAN ' + s1 + s2
    if not a <= t < b: return
    k = (ease(t, a, a + .2) if a > 0 else 1) - (ease(t, b - .15, b) if b < DUR else 0); dy = -round((1 - k) * 84); d = ImageDraw.Draw(im); d.rectangle((0, 38 + dy, W, 71 + dy), fill=OUT); d.rectangle((0, 70 + dy, W, 71 + dy), fill=c); tulis(im, s1, W / 2, 41 + dy); tulis(im, s2, W / 2, 54 + dy, c)
def chip(im, t, a, b, s, y, c=WHITE):
    if a <= t < b: n = int(len(s) * ease(t, a, a + .3)); w = len(s) * 8; x = (W - w) // 2; d = ImageDraw.Draw(im); d.rectangle((x - 5, y - 4, x + w + 3, y + 11), fill=OUT, outline=c); p = huruf(s[:n] or ' ', c); im.paste(p, (x - 3, y - 2), p)
def papan(im, mati, t):
    """deretan 12 bulan: menyala = masih balapan, abu + silang = keluar"""
    d = ImageDraw.Draw(im); d.rectangle((0, 74, W, 86), fill=OUT)
    for i, b in enumerate(BULAN):
        x = 2 + i * 15 - (i > 5); tm = mati.get(b, 99); on = t < tm; baru = 0 <= t - tm < .6 and int(t * 12) % 2; d.rectangle((x, 76, x + 12, 84), fill=WARNA[b] if on else RED if baru else (62, 50, 74)); kecil(d, b, x + 1, 78, OUT if on else WHITE if baru else (150, 132, 168))
        if not on: d.line((x, 85, x + 12, 85), fill=RED)
# ---- pelari
@lru_cache(4000)
def orang(b, pose='lari', f=0, topi=None, hangus=False, kedip=False):
    """sprite 30x34, titik tapak (15, 30). pose: lari, diam, lompat, angkat, tengkurap, duduk; f = fase 0-7"""
    c = (92, 82, 104) if hangus else WARNA[b]; g = mix(c, OUT, .38); l = mix(c, (255, 255, 255), .45); im = Image.new('RGBA', (30, 34)); d = ImageDraw.Draw(im); a = f * math.pi / 4; X, Y = 15, 30
    if pose == 'tengkurap':
        d.line((3, 28, 12, 26), fill=g, width=2); d.line((4, 25, 12, 25), fill=c, width=2); d.rectangle((10, 23, 17, 28), fill=c); d.ellipse((15, 17, 26, 28), fill=c); d.line((20, 28, 28, 27 + f % 2), fill=g, width=2); hx_, hy = 21, 22
    else:
        up = {'lari': round(abs(math.sin(a))), 'lompat': 1}.get(pose, 0); y = Y - up
        if pose == 'lari': K = [(4.4 * math.cos(q), -max(0, 3.4 * math.sin(q))) for q in (a + math.pi, a)]; T = [(-4 * math.cos(a), 3), (4 * math.cos(a), 3)]
        elif pose == 'lompat': K = [(-5, -1), (4, -3)]; T = [(-6, -3), (6, -3)]
        elif pose == 'angkat': K = [(-2, 0), (2, 0)]; q = 1 if f % 2 else -1; T = [(-6, -5 + q), (6, -5 - q)]
        elif pose == 'duduk': K = [(5, 0), (7, 0)]; T = [(-3, 4), (3, 4)]; y += 4
        else: K = [(-2, 0), (2, 0)]; T = [(-4, 3), (4, 3)]
        d.line((X, y - 11, X + T[0][0], y - 11 + T[0][1]), fill=g, width=2)
        for (kx, ky), w in zip(K, (g, c)): d.line((X, y - 6, X + kx, min(Y, Y + ky) - 1), fill=w, width=2); d.line((X + kx, Y + ky - 1, X + kx + 2, Y + ky - 1), fill=w)
        d.rectangle((X - 2, y - 13, X + 2, y - 6), fill=c); d.line((X, y - 11, X + T[1][0], y - 11 + T[1][1]), fill=c, width=2); d.ellipse((X - 6, y - 24, X + 6, y - 13), fill=c); hx_, hy = X, y - 18
    d.line((hx_ - 3, hy - 4, hx_ - 1, hy - 5), fill=l)
    for q in (0, 4):
        if hangus: d.point([(hx_ + q, hy - 1), (hx_ + q + 1, hy), (hx_ + q + 1, hy - 1), (hx_ + q, hy)], WHITE)
        elif kedip: d.line((hx_ + q, hy, hx_ + q + 1, hy), fill=OUT)
        else: d.rectangle((hx_ + q, hy - 2, hx_ + q + 1, hy + 1), fill=(255, 255, 255)); d.rectangle((hx_ + q + 1, hy - 1, hx_ + q + 1, hy), fill=OUT)
    if pose == 'angkat': d.rectangle((hx_ + 1, hy + 3, hx_ + 3, hy + 4), fill=OUT)
    elif not hangus: d.line((hx_ + 2, hy + 3, hx_ + 4, hy + 3), fill=OUT)
    if topi == 'besi': d.pieslice((hx_ - 7, hy - 8, hx_ + 7, hy + 5), 180, 360, fill=(120, 128, 146)); d.line((hx_ - 8, hy - 2, hx_ + 8, hy - 2), fill=(70, 76, 96)); d.line((hx_ - 3, hy - 6, hx_, hy - 7), fill=(220, 226, 238))
    if topi == 'foil': d.polygon([(hx_ - 6, hy - 3), (hx_, hy - 13), (hx_ + 6, hy - 3)], fill=(205, 232, 245)); d.line((hx_ - 1, hy - 10, hx_ - 4, hy - 4), fill=(255, 255, 255)); d.line((hx_ + 2, hy - 8, hx_ + 4, hy - 4), fill=(140, 180, 205))
    A = np.array(im); m = A[..., 3] > 0; o = m | np.roll(m, 1, 0) | np.roll(m, -1, 0) | np.roll(m, 1, 1) | np.roll(m, -1, 1); A[o & ~m] = OUT + (255,); return Image.fromarray(A, 'RGBA')
def pasang(im, b, x, y, label=True, putar=0, **k):
    p = orang(b, **k)
    if putar: p = p.rotate(putar, Image.NEAREST, center=(15, 18))
    x, y = round(x), round(y); im.paste(p, (x - 15, y - 30), p)
    if label:
        d = ImageDraw.Draw(im); yy = y - (22 if k.get('pose') in ('tengkurap', 'duduk') else 34) - (6 if k.get('topi') else 0); d.rectangle((x - 7, yy - 1, x + 6, yy + 5), fill=OUT); kecil(d, b, x - 6, yy, WARNA[b])
def kilat(d, x0, y0, x1, y1, seed, c=(255, 255, 255), tebal=3):
    r = random.Random(seed); P = [(x0, y0)] + [(lerp(x0, x1, i / 7) + r.uniform(-9, 9), lerp(y0, y1, i / 7)) for i in range(1, 7)] + [(x1, y1)]; d.line(P, fill=(150, 120, 255), width=tebal + 3); d.line(P, fill=c, width=tebal)
    for i in (2, 4): q = P[i]; d.line((q, (q[0] + r.choice((-1, 1)) * 14, q[1] + 16)), fill=(190, 170, 255), width=1)
def pantul(t, a, b):
    """0 ke 1 dengan ancang-ancang kecil dan lewat sedikit sebelum diam"""
    k = min(1, max(0, (t - a) / (b - a))); return 0 if k <= 0 else 1 if k >= 1 else -.08 * math.sin(math.pi * k / .18) if k < .18 else 1 - (1 - (k - .18) / .82)**2 * math.cos((k - .18) / .82 * 4.4)
def guncang(im, t, W_, kuat=3, lama=.4):
    for q in W_:
        if 0 <= t - q < lama: r = random.Random(int(t * 30)); k = kuat * (1 - (t - q) / lama); im = im.transform(im.size, Image.AFFINE, (1, 0, round(r.uniform(-k, k)), 0, 1, round(r.uniform(-k, k))))
    return im
def bintang(d, x, y, r, c, n=8, p=0):
    """ledakan komik"""
    P = [(x + (r if i % 2 == 0 else r * .5) * math.cos(p + math.pi * i / n), y + (r if i % 2 == 0 else r * .5) * math.sin(p + math.pi * i / n)) for i in range(2 * n)]; d.polygon(P, fill=c, outline=OUT)
def bola(d, x, y, r, c, ry=None):
    """bola pixel bergaris tepi dengan bayangan dan kilau"""
    ry = ry or r; d.ellipse((x - r - 1, y - ry - 1, x + r + 1, y + ry + 1), fill=OUT); d.ellipse((x - r, y - ry, x + r, y + ry), fill=mix(c, OUT, .28)); d.ellipse((x - r, y - ry, x + r * .72, y + ry * .72), fill=c)
    if r > 4: d.ellipse((x - r * .62, y - ry * .68, x - r * .18, y - ry * .3), fill=mix(c, WHITE, .65))
def kotak(d, x0, y0, x1, y1, c, l=True):
    """kotak bergaris tepi: sisi kiri-atas terang, kanan-bawah gelap"""
    x0, x1 = sorted((x0, x1)); y0, y1 = sorted((y0, y1)); d.rectangle((x0 - 1, y0 - 1, x1 + 1, y1 + 1), fill=OUT); d.rectangle((x0, y0, x1, y1), fill=c)
    if l and x1 - x0 > 4 and y1 - y0 > 4: d.line((x0, y0, x1, y0), fill=mix(c, WHITE, .5)); d.line((x0, y0, x0, y1), fill=mix(c, WHITE, .5)); d.line((x0, y1, x1, y1), fill=mix(c, OUT, .4)); d.line((x1, y0, x1, y1), fill=mix(c, OUT, .4))
def silang(im, x, y, s, k, c=RED):
    """tanda X digambar bertahap, k 0-1"""
    d = ImageDraw.Draw(im); n = int(2 * s)
    for w, q in ((4, OUT), (2, c)):
        for i in range(n + 1):
            for p, on in ((i, i <= n * min(1, k * 2)), (n - i, i <= n * max(0, k * 2 - 1))):
                if on and k > 0: d.rectangle((x - s + p - w, y - s + i - w, x - s + p + w, y - s + i + w), fill=q)
def sambung(im, awal, t):
    """lingkaran terbuka ke frame pertama pada 0,3 detik terakhir: video berputar tanpa patah"""
    k = ease(t, DUR - .32, DUR - .02)
    if k <= 0: return im
    m = Image.new('L', im.size); r = 190 * k; ImageDraw.Draw(m).ellipse((W / 2 - r, 170 - r, W / 2 + r, 170 + r), fill=255); im = im.copy(); im.paste(awal, (0, 0), m); return im
def jalankan(frame, ep):
    global _F; _F = frame
    if sys.argv[1] == 'cek':
        ts = [float(a) for a in sys.argv[2].split()]; k = min(7, len(ts)); sh = Image.new('RGB', ((W + 4) * k, (H + 4) * math.ceil(len(ts) / k)))
        for i, t in enumerate(ts): sh.paste(frame(t), (i % k * (W + 4), i // k * (H + 4)))
        sh.resize((sh.width * 2, sh.height * 2), 0).save(os.path.join(ep, 'cek.png')); return
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', f'{ep}/musik.wav', '-vf', 'scale=1080:1920:flags=neighbor,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-b:v', '9M', '-maxrate', '14M', '-bufsize', '20M', '-af', 'lowpass=f=17000,volume=-0.8dB', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-t', str(DUR), '-movflags', '+faststart', f'{ep}/video.mp4'], stdin=subprocess.PIPE)
    with Pool() as pool:
        for b in pool.imap(_satu, range(FPS * DUR), 6): p.stdin.write(b)
    p.stdin.close(); sys.exit(p.wait())
def _satu(n): return _F(n / FPS).tobytes()
