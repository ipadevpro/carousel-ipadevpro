"""Balapan bulan lahir #1: kolam maizena, magnet, hujan petir, Bulan, es licin."""
import os, sys; EP = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(EP, '../../../template/balap8bit'))
from balap import *
# urutan hasil undian acak (SystemRandom, 31 Des 2026): keluar pertama ... pemenang
UNDI = ['JAN', 'FEB', 'AGU', 'APR', 'MEI', 'DES', 'SEP', 'JUL', 'NOV', 'OKT', 'MAR', 'JUN']
TENGGELAM, HELM, POHON, KAWAH, KALAH, JUARA = UNDI[:3], UNDI[3:6], UNDI[6:8], UNDI[8], UNDI[9:11], UNDI[11]
FOIL = UNDI[9]; HIDUP4 = UNDI[8:]; TOPI = {**{b: 'besi' for b in HELM}, FOIL: 'foil'}
# ---- jalannya kamera (pusat rombongan)
LAJU = [(0, 0), (4.8, 0), (5.1, 60), (12.5, 60), (12.9, 20), (14.5, 20), (14.8, 64), (23.4, 64), (23.8, 30), (25.3, 30), (25.42, 0), (28, 0)]
_dt = 1 / 240; _T = np.arange(0, DUR + _dt, _dt); _P = np.cumsum(np.interp(_T, *zip(*LAJU))) * _dt
P = lambda t: float(np.interp(t, _T, _P))
Z1, Z2, Z3, Z4, FIN = P(8.45) + 12, P(13.7) - 116, P(16.05) + 25, P(19.8) + 20, P(24.75) + 26      # batas ruang
KOL = (P(6.0), P(8.1)); MAG = P(10.0); BUS0 = P(13.7) + 5; PHN = BUS0 - 76; KW = P(18.3); LK = 36; TS = 14.175; TB = 15.11
_r = random.Random(12); OFF = {}
def acak(ids, a, b):
    s = list(ids); _r.shuffle(s); return {m: lerp(a, b, i / max(1, len(s) - 1)) for i, m in enumerate(s)}
o0 = {b: -77 + 14 * i for i, b in enumerate(BULAN)}; o1 = acak(BULAN, -66, 66); hd = [b for b in BULAN if b not in TENGGELAM]; o2 = acak(hd, -52, 60); o3 = acak([b for b in hd if b not in HELM], -30, 34); o4 = acak(HIDUP4, -30, 38)
o4[JUARA] = -34
for b in BULAN: OFF[b] = [(4.8, o0[b]), (6.2, o1[b]), (8.5, o2.get(b, o1[b])), (11.9, o3.get(b, o2.get(b, 0))), *([(13.2, lerp(8, 36, HIDUP4.index(b) / 3))] if b in HIDUP4 else []), (16.1, o4.get(b, 0)), (19.6, o4.get(b, 0))]
OFF[KALAH[0]] += [(22, 32), (23.6, 20), (25.3, 6)]; OFF[KALAH[1]] += [(22, 12), (23.6, 2), (25.3, -14)]; OFF[JUARA] += [(21.4, -20), (22.1, -34), (23.4, -14), (25.2, 52), (25.42, 52)]
xr = lambda b, t: P(t) + kunci(t, OFF[b])
def saat(b, x, a=4.8): return next(t for t in np.arange(a, DUR, 1 / 60) if xr(b, t) >= x)
KELUAR = {}
for i, b in enumerate(TENGGELAM): KELUAR[b] = saat(b, lerp(KOL[0] + 22, KOL[1] - 20, (i + .5) / 3))
for b in HELM: KELUAR[b] = saat(b, MAG - 12)
for b in POHON: KELUAR[b] = TS
KELUAR[KAWAH] = saat(KAWAH, KW)
for b in KALAH: KELUAR[b] = 25.42
def tanah(d, x0, x1, c, l, seed, isi=None):
    """tanah penampang: tepi terang, tekstur batu, isi(d) untuk hiasan"""
    if x1 < 0 or x0 > W: return
    d.rectangle((x0, GY, x1, H), fill=c); d.rectangle((x0, GY, x1, GY + 2), fill=l); d.line((x0, GY + 3, x1, GY + 3), fill=mix(c, OUT, .45)); r = random.Random(seed)
    for _ in range(int((x1 - x0) * .5)):
        x = x0 + r.randrange(max(1, int(x1 - x0) - 6)); y = r.randrange(GY + 8, H); w = r.randrange(2, 7)
        if -8 < x < W: d.rectangle((x, y, x + w, y + r.randrange(1, 4)), fill=mix(c, OUT if r.random() < .6 else l, r.uniform(.12, .32)))
    for i in range(int((x1 - x0) // 44)):      # hiasan dalam tanah
        x = round(x0 + 26 + i * 44 + r.randrange(12)); y = GY + (52 if i % 2 else 72) + r.randrange(10); k = 3 if seed == 4 else r.randrange(4)      # Bulan (seed 4): hanya batu, tidak ada fosil
        w = mix(c, WHITE, .55); g = mix(c, OUT, .6)
        if not -16 < x < W + 16 or x > x1 - 12: continue
        if k == 0: d.line((x - 6, y, x + 6, y + 3), fill=w, width=3); [d.ellipse((x + q - 2, y + p - 2, x + q + 2, y + p + 2), fill=w) for q, p in ((-7, -2), (-7, 2), (7, 1), (7, 5))]
        elif k == 1: d.ellipse((x - 8, y - 8, x + 8, y + 8), fill=w); d.arc((x - 5, y - 5, x + 5, y + 5), 0, 300, fill=g, width=2); d.ellipse((x - 1, y - 1, x + 1, y + 1), fill=g); [d.point((x + 7 * math.cos(q * .8), y + 7 * math.sin(q * .8)), g) for q in range(8)]
        elif k == 2: e = (CYAN, hx('ff8fd0'), YEL)[i % 3]; d.polygon([(x - 6, y - 2), (x - 3, y - 6), (x + 3, y - 6), (x + 6, y - 2), (x, y + 6)], fill=e, outline=OUT); d.line((x - 2, y - 4, x - 3, y - 2), fill=WHITE)
        else: d.ellipse((x - 7, y - 5, x + 7, y + 6), fill=g); d.ellipse((x - 4, y - 3, x + 2, y + 1), fill=mix(c, OUT, .3))
def ruang(im, x0, x1, cols):
    a, b = max(0, x0), min(W, x1)
    if a < b: im.paste(gradasi(W, H, cols).crop((a, 0, b, H)), (a, 0)); return True
def gerbang(d, x, c):
    if -10 < x < W + 10:
        l = mix(c, WHITE, .4); d.rectangle((x - 6, 60, x + 6, GY), fill=OUT); d.rectangle((x - 5, 60, x + 5, GY), fill=c); d.rectangle((x - 5, 60, x - 3, GY), fill=l)
        for y in range(66, GY, 14): d.line((x - 5, y, x + 5, y), fill=mix(c, OUT, .5))
        d.rectangle((x - 9, GY - 5, x + 9, GY + 2), fill=OUT); d.rectangle((x - 8, GY - 4, x + 8, GY + 1), fill=l)
def pusat(x, c, f): return round(x - c * f)
def frame(t):
    c = P(t) - W / 2 - 34 * (ease(t, 12.4, 13.3) - ease(t, 14.5, 15.5)); S = lambda x: round(x - c); im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); z = [S(q) for q in (-400, Z1, Z2, Z3, Z4, 3000)]
    # ==== latar tiap ruang
    if ruang(im, z[0], z[1], (hx('2a1650'), hx('7a3f9e'), hx('ff9a8a'), hx('ffd9a0'))):      # dapur lab
        for i in range(-3, 14):
            x = pusat(i * 46, c, .6) ; X1 = z[1]
            if x > X1: continue
            d.rectangle((x, 150, min(X1, x + 38), 153), fill=hx('5a2c4e')); r = random.Random(i)
            for j in range(3):
                q = x + 4 + j * 12; w = r.choice((hx('57e0c0'), hx('ff6fae'), hx('ffd23f'), hx('6fb4ff'))); h = r.randrange(9, 20)
                if q + 8 < X1: d.rectangle((q + 2, 149 - h, q + 5, 149), fill=hx('f3e6ff')); d.polygon([(q - 1, 149), (q + 8, 149), (q + 5, 149 - h // 2), (q + 2, 149 - h // 2)], fill=w); d.point((q + 2, 146), WHITE)
            if x + 30 < X1: d.rectangle((x + 6, 100, x + 30, 128), fill=hx('4a2560')); d.rectangle((x + 8, 102, x + 28, 126), fill=hx('8fe3ff')); d.line((x + 18, 102, x + 18, 126), fill=hx('4a2560')); d.line((x + 10, 112, x + 15, 104), fill=WHITE)
    if ruang(im, z[1], z[2], (hx('0c2238'), hx('14506a'), hx('2f8f93'), hx('8fd8b0'))):      # pabrik magnet
        for i in range(2, 22):
            x = pusat(i * 40, c, .7)
            if z[1] < x < z[2] - 30: d.rectangle((x, 118, x + 5, GY), fill=hx('0f3a50')); d.line((x, 118, x + 40, 140), fill=hx('0f3a50'), width=2); d.line((x + 40, 118, x, 140), fill=hx('0f3a50'), width=2); q = t * 2 + i; d.ellipse((x + 12, 156, x + 34, 178), fill=hx('0f3a50')); [d.line((x + 23, 167, x + 23 + 13 * math.cos(q + k * 1.047), 167 + 13 * math.sin(q + k * 1.047)), fill=hx('0f3a50'), width=4) for k in range(6)]; d.ellipse((x + 19, 163, x + 27, 171), fill=hx('8fd8b0'))
        d.rectangle((max(0, z[1]), 94, min(W, z[2]), 99), fill=hx('ffb030')); [d.polygon([(x, 99), (x + 6, 94), (x + 11, 94), (x + 5, 99)], fill=OUT) for x in range(z[1] // 12 * 12 - round(c) % 12, min(W, z[2]), 12) if x > z[1]]
    petir = max(math.exp(-7 * (t - TS)) if t >= TS else 0, .7 * math.exp(-7 * (t - TB)) if t >= TB else 0)
    if ruang(im, z[2], z[3], tuple(mix(hx(q), (240, 235, 255), petir * .8) for q in ('0d0b26', '241c52', '4a3f86', '6f6aa8'))):      # hujan petir
        for i in range(-4, 26):
            x = pusat(i * 34, c, .35); r = random.Random(i * 3); w = r.randrange(26, 44); y = r.randrange(88, 106)
            if z[2] - 10 < x < z[3] - 20: d.ellipse((x, y, x + w, y + 18), fill=hx('2c2553')); d.ellipse((x + 8, y - 8, x + w - 6, y + 12), fill=hx('38306a'))
            x = pusat(i * 52, c, .5)
            if z[2] < x + 60 and x < z[3] - 60: d.polygon([(x, GY), (x + 32, 170 + i * 7 % 13), (x + 66, GY)], fill=hx('1d2350'))
    if ruang(im, z[3], z[4], (hx('05040f'), hx('0a0a24'), hx('15163c'), hx('1c1c48'))):      # Bulan
        r = random.Random(4)
        for i in range(90):
            x = (r.randrange(400) - round(c * .1)) % 200; y = r.randrange(88, GY); a = r.random()
            if z[3] < x < z[4] and x < W and a + .3 * math.sin(t * 3 + i) > .25: d.point((x, y), WHITE if a > .5 else hx('8f9cff'))
        x = pusat(KW + 10, c, 1) // 3 + 88
        if z[3] < x - 18 and x + 18 < z[4]: d.ellipse((x - 17, 98, x + 17, 132), fill=hx('2f7bff')); d.ellipse((x - 12, 102, x + 1, 114), fill=hx('4fd07a')); d.ellipse((x + 1, 114, x + 13, 125), fill=hx('4fd07a')); d.arc((x - 17, 98, x + 17, 132), 200, 330, fill=hx('bfe6ff'), width=2); d.line((x - 10, 121, x - 2, 119), fill=WHITE, width=2)
        for i in range(8, 30):
            x = pusat(i * 48, c, .6)
            if z[3] < x and x + 56 < z[4]: d.polygon([(x, GY), (x + 18, 184 - i * 5 % 11), (x + 38, 190), (x + 56, GY)], fill=hx('55557a'))
    if ruang(im, z[4], z[5], (hx('06203f'), hx('0f4a78'), hx('4aa6cf'), hx('d2f4ff'))):      # es
        for k in range(3):
            for x in range(max(0, z[4]), W):
                y = 102 + k * 10 + 7 * math.sin((x + c * .4) * .05 + k + t); q = mix((60, 240, 180), (160, 110, 255), k / 2)
                if (x + k) % 2: d.line((x, y, x, y + 9), fill=q)
        for i in range(12, 40):
            x = pusat(i * 44, c, .6)
            if x > z[4]: h = 24 + i * 11 % 26; d.polygon([(x, GY), (x + 22, GY - h), (x + 46, GY)], fill=hx('8fd0ec')); d.polygon([(x + 22, GY - h), (x + 14, GY - h + 11), (x + 22, GY - h + 8), (x + 29, GY - h + 12)], fill=WHITE)
    # ==== benda di belakang pelari
    k0, k1 = S(KOL[0]), S(KOL[1])
    kw = S(KW)
    kiri = min(W, z[1]); tanah(d, z[0], z[1], hx('7a3b52'), hx('ffb88a'), 1); tanah(d, z[1], z[2], hx('24505c'), hx('8fd8b0'), 2); tanah(d, z[2], z[3], hx('3a2b52'), hx('6fc46a'), 3); tanah(d, z[3], z[4], hx('6c6c8c'), hx('d8d8ee'), 4); tanah(d, z[4], z[4] + 700, hx('3f8fc0'), WHITE, 5)
    if k1 > 0 and k0 < W: d.rectangle((k0, GY - 1, k1, GY + 40), fill=hx('4a2038'))
    if kw > -40 and kw < W + 40: d.rectangle((kw - LK / 2, GY, kw + LK / 2, H), fill=hx('0c0a1e'))
    if t < 5.6:      # garis mulai + bendera
        x = S(92); d.rectangle((x, GY - 62, x + 2, GY), fill=WHITE); w = t * 7
        for i in range(24):
            for j in range(4): q = round(2 * math.sin(i * .35 - w)); d.rectangle((x + 3 + i, GY - 62 + j * 4 + q, x + 3 + i, GY - 59 + j * 4 + q), fill=OUT if (i // 4 + j) % 2 else WHITE)
    m = S(MAG)
    if -60 < m < W + 60:      # magnet derek
        gy = 2 * math.sin(t * 3); d.rectangle((m - 1, 99, m + 1, 112), fill=OUT); d.rectangle((m - 9, 95, m + 9, 102), fill=OUT); d.rectangle((m - 8, 96, m + 8, 101), fill=hx('d8d8ee')); y = 110 + gy
        d.pieslice((m - 26, y, m + 26, y + 46), 180, 360, fill=OUT); d.pieslice((m - 24, y + 2, m + 24, y + 44), 180, 360, fill=RED); d.pieslice((m - 11, y + 13, m + 11, y + 33), 180, 360, fill=hx('14506a'))
        for q in (-1, 1): a, b = sorted((m + q * 11, m + q * 25)); d.rectangle((a - 1, y + 22, b + 1, y + 41), fill=OUT); d.rectangle((a, y + 22, b, y + 32), fill=RED); d.rectangle((a, y + 33, b, y + 40), fill=hx('eef2ff'))
        d.arc((m - 21, y + 5, m + 21, y + 41), 200, 270, fill=hx('ffb0a0'), width=2)
        for i in range(3): r = 12 + ((t * 26 + i * 12) % 36); d.arc((m - r, y + 40 - r * .5, m + r, y + 40 + r * .9), 25, 155, fill=mix(CYAN, hx('2f8f93'), r / 48))
    p = S(PHN)
    if -50 < p < W + 50:      # pohon
        hg = t > TS; d.rectangle((p - 7, 150, p + 7, GY), fill=OUT); d.rectangle((p - 6, 150, p + 6, GY), fill=hx('6b3f2a') if not hg else hx('3a2420')); d.rectangle((p - 6, 150, p - 3, GY), fill=hx('94593a') if not hg else hx('5a3428'))
        for x, y, r in ((-20, 142, 17), (20, 142, 17), (0, 124, 22), (-12, 130, 16), (13, 130, 16)): d.ellipse((p + x - r - 1, y - r - 1, p + x + r + 1, y + r + 1), fill=OUT)
        for x, y, r in ((-20, 142, 17), (20, 142, 17), (0, 124, 22), (-12, 130, 16), (13, 130, 16)): d.ellipse((p + x - r, y - r, p + x + r, y + r), fill=hx('2f8a4a') if not hg else hx('3c3a3a'))
        for x, y, r in ((-6, 118, 9), (-24, 137, 7), (14, 134, 7)): d.ellipse((p + x - r, y - r, p + x + r, y + r), fill=hx('58c468') if not hg else hx('5c5252'))
        if hg:
            d.line([(p + 1, 146), (p - 2, 160), (p + 2, 172), (p - 1, 190), (p + 1, GY)], fill=hx('ffb030'), width=2)
            for i in range(5): f = 4 + 4 * abs(math.sin(t * 9 + i * 2)); x = p - 24 + i * 12; y = 124 + (i * 7) % 12; d.polygon([(x - 4, y), (x, y - f * 2), (x + 4, y)], fill=hx('ff6a2a')); d.polygon([(x - 2, y), (x, y - f), (x + 2, y)], fill=YEL)
    f = S(FIN)
    if f < W + 40:      # garis finis
        for q in (0, 6): d.rectangle((f + q * 6 - 1, 112, f + q * 6 + 4, GY), fill=OUT); d.rectangle((f + q * 6, 112, f + q * 6 + 3, GY), fill=YEL)
        d.rectangle((f - 5, 104, f + 45, 121), fill=OUT)
        for i in range(12):
            for j in range(4): d.rectangle((f - 4 + i * 4, 105 + j * 4, f - 1 + i * 4, 108 + j * 4), fill=WHITE if (i + j) % 2 else OUT)
        for j in range(8): d.rectangle((f + 2 + 4 * (j % 2), GY + j * 4, f + 5 + 4 * (j % 2), GY + 3 + j * 4), fill=OUT)
    # ==== pelari
    naik = {b: saat_bus[b] for b in HIDUP4}; busx = BUS0 if t < 14.45 else max(BUS0, P(t) + lerp(BUS0 - P(14.45), 8, ease(t, 14.45, 15.2))) if t < 16 else P(16) + 8; turun = 16.0; depan = []
    def lari(b, i):
        x = xr(b, t); tm = KELUAR.get(b, 99); y = GY + 3 * (i % 3); fs = int(x / 3.2) % 8; kd = (t * 1.3 + i * .37) % 2 < .1; top = TOPI.get(b)
        if t < 4.8: j = abs(math.sin(t * 5.2 + i * .52)); return pasang(im, b, S(x), GY + 3 - 7 * j, pose='lompat' if j > .5 else 'diam', topi=top, kedip=kd)
        if b in TENGGELAM and t > tm:
            q = t - tm; X = xr(b, tm); return pasang(im, b, S(X), GY + 13 * ease(q, .35, 1.6) + (1.2 * math.sin(t * 7) if q > 1.6 else 0), pose='diam' if q < .35 else 'angkat', f=int(q * 10), topi=top)
        if b in HELM and t > tm:
            q = ease(t, tm, tm + .32); k = HELM.index(b); X = lerp(xr(b, tm), MAG + (-18, 0, 18)[k], q); Y = lerp(GY, (184, 180, 184)[k] + 2 * math.sin(t * 3), q * q); return pasang(im, b, S(X), Y, pose='angkat', f=int(t * 8), topi=top)
        if b in POHON:
            k = POHON.index(b); X = min(x, PHN + (-15, 15)[k]) if x < PHN + 15 or t > 11 else x; diam = x >= X + .5
            if t > TS: return pasang(im, b, S(PHN + (-15, 15)[k]), GY + 4, pose='duduk', hangus=True)
            return pasang(im, b, S(X), y if not diam else GY + 4, pose='diam' if diam else 'lari', f=fs, topi=top, kedip=kd)
        if b in HIDUP4 and naik[b] <= t < turun: return
        if b == KAWAH and t > tm: q = t - tm; return pasang(im, b, S(KW), GY + 10 * q + 60 * q * q, pose='angkat', f=int(q * 10), topi=top)
        if Z3 - 5 < x < Z4 - 20 and t > 16:      # lompatan Bulan: parabola terhadap x
            L = 92; u = ((x - KW) / L + .5) % 1; h = 58 * 4 * u * (1 - u)
            if b == KAWAH and KW - L / 2 < x < KW: h = 20 * 4 * ((x - KW + L / 2) / (L / 2)) * (1 - (x - KW + L / 2) / (L / 2))
            d.ellipse((S(x) - 5, GY - 1, S(x) + 5, GY + 2), fill=hx('9a9ab8')) if abs(x - KW) > LK / 2 else None
            return pasang(im, b, S(x), GY - h, pose='lompat' if h > 4 else 'lari', f=fs, topi=top, kedip=kd)
        if x > Z4 + 10 and t < 25.42:
            if b == JUARA and t > 21.5:
                if t < 22.0: return pasang(im, b, S(x), GY - 14 * math.sin(math.pi * (t - 21.5) / .5), pose='angkat', f=int(t * 12), putar=-90 * ease(t, 21.5, 22.0))
                for i in range(4): q = (t * 5 + i * .25) % 1; d.point((S(x) - 8 - 16 * q, GY - 1 - 6 * q * (i % 3)), WHITE)
                return pasang(im, b, S(x), GY + 1, pose='tengkurap', f=int(t * 6))
            w = 12 * math.sin(t * 9 + i * 2); return pasang(im, b, S(x), y, pose='lari', f=int(t * 26) % 8, topi=top, putar=w)      # kaki selip di es
        pool = KOL[0] < x < KOL[1]
        if pool: q = (x / 3.2) % 4; d.line((S(x) - 6 - q, GY - 1, S(x) - 3 - q, GY - 4), fill=WHITE); depan.append((S(x), q))
        if t < 7 and not pool: q = (x * .13) % 1; d.rectangle((S(x) - 8 - 6 * q, GY - 2 - 4 * q, S(x) - 6 - 6 * q, GY - 1 - 4 * q), fill=hx('ffe0c0'))
        pasang(im, b, S(x), y if not pool else GY, pose='lari', f=fs, topi=top, kedip=kd)
    ur = [b for b in BULAN if b != JUARA] + [JUARA]
    for b in ur:
        if not (t >= 25.42): lari(b, BULAN.index(b))
    # ==== benda di depan pelari
    if k1 > 0 and k0 < W:      # kolam maizena
        a, b = k0, k1; d.rectangle((a, GY + 1, b, GY + 40), fill=hx('d9c8f0')); d.rectangle((a, GY + 1, b, GY + 3), fill=WHITE)
        for i in range(16):
            r = random.Random(i); x = a + 6 + r.random() * (b - a - 14); y = GY + 9 + (r.random() * 28 - t * r.uniform(2, 6)) % 28; q = r.randrange(1, 4); d.ellipse((x, y, x + q, y + q), fill=hx('f6ecff') if i % 2 else hx('b49cd8'))
        for x, q in depan: d.line((x - 7 - q, GY + 1, x + 7 + q, GY + 1), fill=hx('b49cd8')); d.line((x - 4, GY + 5, x + 4, GY + 5), fill=hx('8f74c0'))
        d.rectangle((a - 3, GY - 1, a, GY + 43), fill=OUT); d.rectangle((b, GY - 1, b + 3, GY + 43), fill=OUT); d.rectangle((a, GY + 41, b, GY + 43), fill=OUT)
        x = (max(a, 0) + min(b, W)) // 2
        if b - a > 60 and min(b, W) - max(a, 0) > 122: tulis(im, 'MAIZENA + AIR', x, GY + 18, hx('fff8e8'))
    if -40 < kw < W + 40:
        for q in (-1, 1): a, b = sorted((kw + q * LK / 2, kw + q * (LK / 2 + 12))); d.rectangle((a, GY, b, H), fill=hx('8a8aaa')); d.rectangle((a, GY, b, GY + 3), fill=WHITE)
    bx = S(busx)
    if 12.3 <= t < 17.6 and -60 < bx < W + 60:      # mobil tertutup (logam)
        j = round(math.sin(t * 22)) if t > 14.45 else 0; y = GY + 2 + j; d.rectangle((bx - 40, y - 43, bx + 40, y - 6), fill=OUT); d.rectangle((bx - 39, y - 42, bx + 39, y - 7), fill=hx('ffc61a')); d.rectangle((bx - 39, y - 42, bx + 39, y - 39), fill=hx('ffe98a')); d.rectangle((bx - 39, y - 14, bx + 39, y - 11), fill=hx('d8761a')); d.rectangle((bx + 36, y - 18, bx + 40, y - 14), fill=WHITE)
        for i in range(4):
            x = bx - 36 + i * 18; d.rectangle((x, y - 37, x + 15, y - 20), fill=OUT); d.rectangle((x + 1, y - 36, x + 14, y - 21), fill=hx('9fe4ff'))
            b = HIDUP4[i]
            if naik[b] <= t < turun: s = orang(b, 'diam', topi=TOPI.get(b)).crop((8, 1 if b == FOIL else 5, 22, 17 if b == FOIL else 20)); im.paste(s, (x + 1, y - 21 - s.height), s); kecil(d, b, x + 2, y - 19, OUT)
        for q in (-24, 24): d.ellipse((bx + q - 8, y - 12, bx + q + 8, y + 4), fill=OUT); d.ellipse((bx + q - 4, y - 8, bx + q + 4, y), fill=hx('b8b8cc'))
        if TB <= t < TB + .75:
            r = random.Random(int(t * 24))
            for q in (0, 1): d.line([(bx - 42 + i * 7, y - 44 + r.randrange(-3, 3)) for i in range(13)] + [(bx + 43 + r.randrange(-3, 3), y - 44 + i * 6) for i in range(8)], fill=(WHITE, hx('8f7bff'))[q], width=2 - q); d.line([(bx - 43 + r.randrange(-3, 3), y - 44 + i * 6) for i in range(8)], fill=(WHITE, hx('8f7bff'))[q], width=2 - q)
    if 12.1 < t < 17.2:      # hujan
        r = random.Random(1)
        for i in range(70):
            x = (r.randrange(400) - t * 60 - c) % 220 - 10; y = 62 + (r.randrange(200) + t * 330) % (GY - 62)
            if z[2] < x < z[3]: d.line((x, y, x - 2, y + 7), fill=hx('9fb4ff'))
    if TS <= t < TS + .28: kilat(d, p + 14, 60, p, 108, int(t * 20)); kilat(d, p, 120, p + 2, GY, int(t * 20) + 5, tebal=2)
    if TB <= t < TB + .28: kilat(d, bx + 26, 60, bx + 4, GY - 42, int(t * 20) + 9)
    for i, (x, w) in enumerate(((Z1, hx('2f8f93')), (Z2, hx('5a4aa0')), (Z3, hx('8a8aaa')), (Z4, hx('5ab4e0')))): gerbang(d, S(x), w)
    for q in (TS, TB):
        if 0 <= t - q < .07: im = Image.blend(im, Image.new('RGB', im.size, (255, 255, 255)), .75)
    if any(0 <= t - q < .45 for q in (TS, TB)): r = random.Random(int(t * 30)); im = im.transform(im.size, Image.AFFINE, (1, 0, r.randrange(-3, 4), 0, 1, r.randrange(-3, 4)))
    q = Image.new('RGB', im.size); q.paste(im.crop((0, 0, W, 20)), (0, 0)); q.paste(im, (0, 20)); im = q      # dunia turun 20 piksel: ruang untuk judul
    if t >= 25.42: im = juara(im, t)
    # ==== teks
    d = ImageDraw.Draw(im); mati = KELUAR; papan(im, mati, t)
    judul(im, t, 0, 4.75, 'BULAN LAHIRMU', '= JAGOANMU!'); judul(im, t, 4.8, 8.45, 'LARI = JADI PADAT', 'BERHENTI = AMBLAS', CYAN); judul(im, t, 8.45, 12.3, 'HELM BESI DITARIK', 'ALUMINIUM TIDAK', RED)
    judul(im, t, 12.3, TS + .2, 'HUJAN PETIR!', 'PILIH TEMPAT AMAN', YEL); judul(im, t, TS + .2, 16.05, 'JANGAN BERTEDUH', 'DI BAWAH POHON', RED)
    judul(im, t, 16.05, 19.8, 'DI BULAN, GRAVITASI', '1/6 GRAVITASI BUMI', hx('c8c8ff')); judul(im, t, 19.8, 22.4, 'ES ITU LICIN', 'KAKI SULIT MENDORONG', CYAN); judul(im, t, 22.4, 25.42, 'KELEMBAMAN', 'TERUS MELUNCUR!', YEL); judul(im, t, 25.42, 28.1, 'BULANMU KELUAR', 'DI RINTANGAN MANA?')
    chip(im, t, 1.0, 3.0, 'PILIH SEBELUM START', 246, YEL); chip(im, t, TB, 16.05, 'MOBIL LEBIH AMAN', 246, CYAN)
    for a, s, w in ((3.0, '3', RED), (3.6, '2', hx('ff9a3c')), (4.2, '1', YEL), (4.8, 'GO!', CYAN)):
        if a <= t < a + .58: k = ease(t, a, a + .12); tulis(im, s, W / 2, 122 + 14 * (1 - k), w, 5 if len(s) == 1 else 4)
    return im
def juara(im, t):
    """podium: pemenang besar + dua lainnya"""
    bg = np.array(gradasi(W, H, (hx('3a1470'), hx('b0308a'), hx('ff8a4a'), hx('ffe07a')))); y, x = np.mgrid[0:H, 0:W]; a = (np.arctan2(y - 150, x - 90) * 12 / (2 * math.pi) + t * .5) % 1 < .5; bg[a] = (bg[a] * .82 + np.array([255, 240, 180]) * .18).astype(np.uint8); im = Image.fromarray(bg); d = ImageDraw.Draw(im)
    for x0, x1, y, n, w in ((14, 60, 232, '3', hx('c9824a')), (120, 166, 222, '2', hx('b8c4d8')), (58, 122, 206, '1', YEL)): d.rectangle((x0 - 1, y - 1, x1 + 1, H), fill=OUT); d.rectangle((x0, y, x1, H), fill=w); d.rectangle((x0, y, x1, y + 3), fill=WHITE); d.rectangle((x0, y + 4, x0 + 3, H), fill=mix(w, WHITE, .4)); tulis(im, n, (x0 + x1) / 2, y + 9, WHITE, 2)
    for b, X, Y, s, p in ((KALAH[1], 37, 232, 1.6, 0), (KALAH[0], 143, 222, 1.6, 1), (JUARA, 90, 206, 3, 2)):
        j = abs(math.sin((t - 25.42) * math.pi / .4688 + p)) * (9 if p == 2 else 3); q = orang(b, 'angkat' if p == 2 else 'diam', f=int(t * 6), topi=TOPI.get(b)); q = q.resize((round(30 * s), round(34 * s)), 0); im.paste(q, (round(X - 15 * s), round(Y - 30.5 * s - j)), q)
    d.rectangle((0, 90, W, 112), fill=OUT); tulis(im, JUARA + ' JUARA!', 90, 91, WARNA[JUARA], 2); r = random.Random(3)
    for i in range(60): x = (r.randrange(W) + 8 * math.sin(t * 3 + i)) % W; y = 114 + (r.randrange(206) + (t - 25.42) * r.uniform(50, 90)) % 206; d.rectangle((x, y, x + 1 + i % 2, y + 1 + (i + int(t * 8)) % 2), fill=list(WARNA.values())[i % 12])
    return im
saat_bus = {b: saat(b, BUS0 - 6, 12.3) for b in HIDUP4}
if __name__ == '__main__': print({k: round(float(v), 2) for k, v in KELUAR.items()}, {k: round(float(v), 2) for k, v in saat_bus.items()}); jalankan(frame, EP)
