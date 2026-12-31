"""Balapan generik: arena.py cukup berisi UNDI dan 5 ruang (dict).  from lomba import *; L = Lomba(__file__, UNDI, RUANG, ...); if __name__ == '__main__': L.jalan()
Ruang: cols (gradasi), tanah (warna, tepi), hias (bool), latar(K), belakang(K), depan(K), judul (2 baris, warna), keluar (nama animasi), gerak(K, b, x, i) -> dict(dy, pose, f, putar), jarak, suara (nama efek), pagar (warna)
K: im, d, t, S(x dunia) -> x layar, X0/X1 batas ruang di layar, XO = x dunia rintangan, c = x kamera"""
from balap import *
JML = (3, 3, 2, 1)
class K_: pass
class Lomba:
    def __init__(s, berkas, UNDI, RUANG, podium=('3a1470', 'b0308a', 'ff8a4a', 'ffe07a'), chip1='PILIH SEBELUM START', seed=1, topi=None, akhir=('BULANMU KELUAR', 'DI RINTANGAN MANA?'), juara=None, garis_finis=None, judul_awal=('BULAN LAHIRMU', '= JAGOANMU!'), melayang=False):
        assert sorted(UNDI) == sorted(BULAN) and len(RUANG) == 5; s.ep = os.path.dirname(os.path.abspath(berkas)); s.U = UNDI; s.R = RUANG; s.pod = tuple(map(hx, podium)); s.chip1 = chip1; s.topi = topi or {}; s.akhir = akhir; s.fj = juara; s.fg = garis_finis; s.ja = judul_awal; s.mly = melayang
        laju = [(0, 0), (4.8, 0), (5.1, 60), (12.5, 60), (12.9, 34), (14.6, 34), (15, 62), (23.4, 62), (23.8, 30), (25.3, 30), (25.42, 0), (28, 0)]; dt = 1 / 240; s.T = np.arange(0, DUR + dt, dt); s.Pc = np.cumsum(np.interp(s.T, *zip(*laju))) * dt; P = s.P
        s.kel = [UNDI[:3], UNDI[3:6], UNDI[6:8], UNDI[8:9]]; s.KALAH = UNDI[9:11]; s.J = UNDI[11]; s.XO = [P(7.0), P(10.4), P(14.0), P(18.0), P(24.75) + 26]; s.Z = [-400, P(8.45) + 14, P(12.3) + 14, P(16.05) + 14, P(19.8) + 14, 4000]
        r = random.Random(seed); hidup = list(BULAN); O = {b: [(4.8, -77 + 14 * i)] for i, b in enumerate(BULAN)}
        for t, lebar, buang in ((6.2, 66, []), (8.9, 56, s.kel[0]), (12.2, 44, s.kel[1]), (16.2, 36, s.kel[2]), (19.6, 30, s.kel[3])):
            hidup = [b for b in hidup if b not in buang]; q = hidup[:]; r.shuffle(q)
            if t > 16: q.remove(s.J); q.insert(0, s.J)
            for i, b in enumerate(q): O[b].append((t, lerp(-lebar, lebar, i / max(1, len(q) - 1))))
        O[s.KALAH[0]] += [(22, 30), (23.6, 18), (25.3, 5)]; O[s.KALAH[1]] += [(22, 10), (23.6, 0), (25.3, -16)]; O[s.J] += [(21.5, -26), (22.1, -36), (23.4, -14), (25.2, 54), (25.42, 54)]; s.O = O; s.KELUAR = {}
        for g, xo, R in zip(s.kel, s.XO, RUANG):
            for i, b in enumerate(g): s.KELUAR[b] = s.saat(b, xo + (i - (len(g) - 1) / 2) * R.get('jarak', 24))
        for b in s.KALAH: s.KELUAR[b] = 25.42
        s.awal = None
    def P(s, t): return float(np.interp(t, s.T, s.Pc))
    def xr(s, b, t): return s.P(t) + kunci(t, s.O[b])
    def saat(s, b, x): return float(next(t for t in np.arange(4.8, DUR, 1 / 60) if s.xr(b, t) >= x))
    def ruang(s, x): return next(i for i in range(5) if x < s.Z[i + 1])
    # ---- animasi keluar; q = detik sejak keluar
    def keluar(s, K, g, b, q, k):
        m = s.R[g]['keluar']; X = K.S(s.xr(b, s.KELUAR[b])); im, d = K.im, K.d; f = int(q * 10); tp = s.topi.get(b); y0 = GY - (s.tinggi(b, K.t) if s.mly else 0)
        def kecilkan(sx, sy, **a):
            p = orang(b, topi=tp, **a); n = p.resize((max(1, round(30 * sx)), max(1, round(34 * sy))), 0); im.paste(n, (round(X - n.width / 2), round(y0 - 30 * sy)), n)
        if m == 'amblas': pasang(im, b, X, GY + 60 * ease(q, .15, 1.8), pose='angkat', f=f, topi=tp)
        elif m == 'meleleh':
            e = ease(q, .2, 1.3); d.ellipse((X - 5 - 9 * e, GY - 2, X + 5 + 9 * e, GY + 3), fill=WARNA[b], outline=OUT)
            if e < .95: kecilkan(1 + .5 * e, 1 - .85 * e, pose='angkat', f=f)
        elif m == 'larut':
            e = ease(q, .3, 1.5)
            if e < .97: kecilkan(1 - .6 * e, 1 - .75 * e, pose='angkat', f=f)
            for i in range(7): h = (q * 1.1 + i * .14) % 1; bola(d, X - 10 + i * 3.4, GY - 4 - 26 * h, 1 + 2 * (1 - h), mix(WARNA[b], WHITE, .5)) if q < 2.2 else None
        elif m == 'serap':
            e = ease(q, .2, 1.0); Y = GY + 50 * e; dx = 70 * max(0, q - 1.0)
            if X + dx > K.S(s.Z[g + 1]) - 14: return
            pasang(im, b, X + dx, Y + 2 * math.sin(q * 9), pose='angkat', f=f, topi=tp)
        elif m == 'kering':
            e = ease(q, .1, 1.0); kecilkan(1 - .35 * e, 1 - .45 * e, pose='angkat' if e < .6 else 'diam', f=f, hangus=e > .75)
            for i in range(6): h = (q * .9 + i * .17) % 1; d.ellipse((X - 12 + i * 5, GY - 14 - 50 * h, X - 9 + i * 5, GY - 10 - 50 * h), fill=hx('6fd0ff')) if q < 1.8 else None
        elif m == 'batuk':
            if q < .55: pasang(im, b, X, GY + 44 * ease(q, 0, .5), pose='angkat', f=f, topi=tp)
            else: h = q - .55; pasang(im, b, X - 26 * h, GY + 44 - 250 * h + 60 * h * h, pose='angkat', f=f, topi=tp, putar=h * 500)
        elif m == 'pental': pasang(im, b, X - 60 * q, GY - 120 * q + 110 * q * q, pose='angkat', f=f, topi=tp, putar=q * 460)
        elif m == 'beku':
            pasang(im, b, X, y0, pose='angkat', f=0, topi=tp); e = ease(q, .1, .45)
            if e > 0: Y = y0 - 29 * e; o = Image.new('RGB', (26, max(2, round(30 * e))), hx('9fe8ff')); bx = (round(X - 13), round(Y - 1)); a = im.crop((bx[0], bx[1], bx[0] + 26, bx[1] + o.height)); im.paste(Image.blend(a, o, .5), bx); d.rectangle((bx[0], bx[1], bx[0] + 25, bx[1] + o.height), outline=WHITE); d.line((bx[0] + 4, bx[1] + 4, bx[0] + 4, bx[1] + min(14, o.height)), fill=WHITE, width=2)
        elif m == 'sengat': pasang(im, b, X + (random.Random(f * 3).randrange(-2, 3) if q < .5 else 0), y0 + 34 * max(0, q - .5)**2, pose='angkat', f=f, hangus=int(q * 14) % 2 == 0 if q < .5 else True, putar=0 if q < .5 else 160); [d.line((X, y0 - 14, X + 18 * math.cos(i * 1.05 + f), y0 - 14 + 18 * math.sin(i * 1.05 + f)), fill=YEL) for i in range(6)] if q < .4 else None
        elif m == 'hilang':
            if q < 1.4: pasang(im, b, X - 30 * q * (-1) ** k, y0 - 10 * q, pose='angkat', f=f, topi=tp, putar=q * 200)
        elif m == 'telan': 
            if q < .35: e = ease(q, 0, .35); px, py = K.mulut; pasang(im, b, lerp(X, px, e), lerp(y0, py + 14, e), pose='angkat', f=f, topi=tp, putar=q * 300)
        elif m == 'gepeng': e = pantul(q, .1, .5); kecilkan(1 - .5 * e, 1 - .55 * e, pose='angkat', f=f)
    def tinggi(s, b, t):
        i = BULAN.index(b); return (26 + 17 * math.sin(t * 1.7 + i * 2.1) + 6 * math.sin(t * 3.1 + i)) * ease(t, 4.8, 5.6) if s.mly else 0
    def lari(s, K, b):
        t = K.t; i = BULAN.index(b); tm = s.KELUAR.get(b, 99); x = s.xr(b, t); tp = s.topi.get(b); kd = (t * 1.3 + i * .37) % 2 < .1
        if t < 4.8:
            j = abs(math.sin(t * 5.2 + i * .52)) * 5; q = t - .15 - i * .2; j += 26 * math.sin(math.pi * q / .42) if 0 < q < .42 else 0; return pasang(K.im, b, K.S(x), GY + 3 - j, pose='angkat' if j > 8 else 'lompat' if j > 3 else 'diam', f=int(t * 8), topi=tp, kedip=kd)
        if t > tm: g = next(i for i, q in enumerate(s.kel) if b in q); return s.keluar(K, g, b, t - tm, s.kel[g].index(b))
        g = s.ruang(x); a = dict(dy=0, pose='lari', f=int(x / 3.2) % 8, putar=0); K.XO = s.XO[g]
        if s.mly: a.update(dy=s.tinggi(b, t), pose='lompat' if int(t * 6 + i) % 2 else 'lari', putar=-48)
        if b == s.J and t > 21.5 and s.fj: a.update(s.fj(K, b, x, t))
        elif s.R[g].get('gerak'): a.update(s.R[g]['gerak'](K, b, x, i) or {})
        if not s.mly and a['dy'] < 2 and g < 5: q = (x * .13 + i * .3) % 1; K.d.rectangle((K.S(x) - 8 - 6 * q, GY - 2 - 4 * q, K.S(x) - 6 - 6 * q, GY - 1 - 4 * q), fill=s.R[g]['tanah'][1])
        dy = a.pop('dy'); pasang(K.im, b, K.S(x), GY + (3 * (i % 3) if dy < 2 and not s.mly else 0) - dy, topi=tp, kedip=kd, **a)
    def tanah(s, d, x0, x1, R, n):
        if x1 < 0 or x0 > W: return
        c, l = R['tanah']; a, b = max(-2, x0), min(W + 2, x1); d.rectangle((a, GY, b, H), fill=c); d.rectangle((a, GY, b, GY + 2), fill=l); d.line((a, GY + 3, b, GY + 3), fill=mix(c, OUT, .45)); r = random.Random(n)
        for _ in range(int((min(x1, x0 + 700) - x0) * .5)):
            x = x0 + r.randrange(max(1, int(min(x1, x0 + 700) - x0) - 6)); y = r.randrange(GY + 8, H); w = r.randrange(2, 7); k = r.uniform(.12, .32); z = r.random() < .6; h = r.randrange(1, 4)
            if -8 < x < W: d.rectangle((x, y, x + w, y + h), fill=mix(c, OUT if z else l, k))
    def frame(s, t):
        n = round(t * FPS); K = K_(); c = s.P(t) - W / 2; K.t = t; K.c = c; K.S = lambda x: round(x - c); K.L = s; im = Image.new('RGB', (W, H)); z = [round(q - c) for q in s.Z]
        for i, R in enumerate(s.R):
            a, b = max(0, z[i]), min(W, z[i + 1])
            if a >= b: continue
            K.im = gradasi(W, H, tuple(map(hx, R['cols']))).copy(); K.d = ImageDraw.Draw(K.im); K.X0, K.X1, K.XO = z[i], z[i + 1], s.XO[i]
            if R.get('latar'): R['latar'](K)
            s.tanah(K.d, z[i], z[i + 1], R, i)
            if R.get('belakang'): R['belakang'](K)
            im.paste(K.im.crop((a, 0, b, H)), (a, 0))
        K.im, K.d = im, ImageDraw.Draw(im); d = K.d
        if t < 5.8:
            x = K.S(92); d.rectangle((x, GY - 62, x + 2, GY), fill=WHITE)
            for i in range(24):
                for j in range(4): q = round(2 * math.sin(i * .35 - t * 7)); d.rectangle((x + 3 + i, GY - 62 + j * 4 + q, x + 3 + i, GY - 59 + j * 4 + q), fill=OUT if (i // 4 + j) % 2 else WHITE)
        if K.S(s.XO[4]) < W + 70: (s.fg or finis)(K, K.S(s.XO[4]))
        for g in range(5):      # rintangan harus siap sebelum pelari digambar (mis. mulut ikan)
            if s.R[g].get('siap'): K.XO = s.XO[g]; s.R[g]['siap'](K)
        atas = im.crop((0, 0, W, 66))
        if t < 25.42:
            for b in [b for b in BULAN if b != s.J] + [s.J]: s.lari(K, b)
        for i, R in enumerate(s.R):
            if R.get('depan') and max(0, z[i]) < min(W, z[i + 1]): K.X0, K.X1, K.XO = z[i], z[i + 1], s.XO[i]; K.im = im.copy(); K.d = ImageDraw.Draw(K.im); R['depan'](K); a, b = max(0, z[i]), min(W, z[i + 1]); im.paste(K.im.crop((a, 0, b, H)), (a, 0))
        im.paste(atas, (0, 0))
        for b, tm in s.KELUAR.items():      # ledakan komik + nama yang keluar
            q = t - tm; X = K.S(s.xr(b, tm)); Y = GY - s.tinggi(b, tm)
            if tm < 25 and 0 <= q < .16: bintang(d, X, Y - 14, 26 - 60 * q, WHITE if q < .07 else YEL, p=q * 9)
            if tm < 25 and 0 <= q < 1.1: tulis(im, b, min(max(X, 16), W - 16), Y - 56 - 14 * pantul(q, 0, .3), WARNA[b], 1)
        for i in range(1, 5): pagar(d, z[i], hx(s.R[i].get('pagar', '8a8aaa')))
        q = Image.new('RGB', im.size); q.paste(im.crop((0, 0, W, 20)), (0, 0)); q.paste(im, (0, 20)); im = q
        im = guncang(im, t, [tm for b, tm in s.KELUAR.items() if tm < 25], 2.4, .3)
        if t >= 25.42: im = s.podium(t)
        papan(im, s.KELUAR, t); J = [(0, 4.75), (4.8, 8.45), (8.45, 12.3), (12.3, 16.05), (16.05, 19.8), (19.8, 22.3)]; judul(im, t, *J[0], *s.ja)
        for i, R in enumerate(s.R): judul(im, t, *J[i + 1], *R['judul'])
        judul(im, t, 22.3, 25.42, *s.R[4]['judul2']); judul(im, t, 25.42, 28.1, *s.akhir); chip(im, t, .7, 3.0, s.chip1, 246, YEL)
        for i, R in enumerate(s.R):
            if R.get('chip'): chip(im, t, J[i + 1][0] + 1.5, J[i + 1][1], R['chip'], 246, CYAN)
        for a, q, w in ((3.0, '3', RED), (3.6, '2', hx('ff9a3c')), (4.2, '1', YEL), (4.8, 'GO!', CYAN)):
            if a <= t < a + .58: tulis(im, q, W / 2, 126 - 6 * pantul(t, a, a + .25), w, 5 if len(q) == 1 else 4)
        if t > DUR - .33 and s.awal is None: s.awal = 1; s.awal = s.frame(0.)
        return sambung(im, s.awal, t) if s.awal not in (None, 1) else im
    def podium(s, t):
        bg = np.array(gradasi(W, H, s.pod)); y, x = np.mgrid[0:H, 0:W]; a = (np.arctan2(y - 150, x - 90) * 12 / (2 * math.pi) + t * .5) % 1 < .5; bg[a] = (bg[a] * .82 + np.array([255, 240, 180]) * .18).astype(np.uint8); im = Image.fromarray(bg); d = ImageDraw.Draw(im); e = pantul(t, 25.42, 25.9)
        for x0, x1, y, n, w in ((14, 60, 232, '3', hx('c9824a')), (120, 166, 222, '2', hx('b8c4d8')), (58, 122, 206, '1', YEL)): y += round((1 - e) * 90); kotak(d, x0, y, x1, H + 4, w); d.rectangle((x0, y, x1, y + 3), fill=WHITE); tulis(im, n, (x0 + x1) / 2, y + 9, WHITE, 2)
        for b, X, Y, k, p in ((s.KALAH[1], 37, 232, 1.6, 0), (s.KALAH[0], 143, 222, 1.6, 1), (s.J, 90, 206, 3, 2)):
            Y += round((1 - e) * 90); j = abs(math.sin((t - 25.42) * math.pi / .4688 + p)) * (9 if p == 2 else 3); q = orang(b, 'angkat' if p == 2 else 'diam', f=int(t * 6), topi=s.topi.get(b)); sq = 1 + (.10 if j < 1.5 else -.03); q = q.resize((round(30 * k * sq), round(34 * k / sq)), 0); im.paste(q, (round(X - 15 * k * sq), round(Y - 30.5 * k / sq - j)), q)
        d.rectangle((0, 90, W, 112), fill=OUT); tulis(im, s.J + ' JUARA!', 90, 91, WARNA[s.J], 2); r = random.Random(3)
        for i in range(70): x = (r.randrange(W) + 8 * math.sin(t * 3 + i)) % W; y = 114 + (r.randrange(206) + (t - 25.42) * r.uniform(50, 90)) % 206; d.rectangle((x, y, x + 1 + i % 2, y + 1 + (i + int(t * 8)) % 2), fill=list(WARNA.values())[i % 12])
        return im
    def suara(s, efek, ting):
        """efek dasar semua balapan: perkenalan, hitung mundur, tiap yang keluar, podium"""
        for i in range(12): efek('lompat2', .15 + i * .2, .16, 1 + i * .05); ting(.15 + i * .2, 72 + (0, 2, 4, 5, 7, 9, 11, 12, 14, 16, 17, 19)[i], .05)
        for t in (3.0, 3.6, 4.2): efek('hitung', t, .5)
        efek('mulai', 4.8, .6); efek('wus', 4.85, .4)
        for g, R in zip(s.kel, s.R):
            for b in g:
                for n, dt, v, nd in R['suara']: efek(n, s.KELUAR[b] + dt, v, nd)
        for t in (8.45, 12.3, 16.05, 19.8): efek('wus2', t - .1, .4)
        efek('menang', 25.42, .55); efek('sorak', 25.5, .35); efek('popper', 25.45, .5); efek('popper', 26.36, .35, 1.2)
        for i in range(5): efek('mendarat', 25.42 + i * .4688, .25)
    def jalan(s): print({k: round(v, 2) for k, v in s.KELUAR.items()}, 'JUARA', s.J); jalankan(s.frame, s.ep)
def finis(K, f):
    d = K.d
    for q in (0, 36): d.rectangle((f + q - 1, 112, f + q + 4, GY), fill=OUT); d.rectangle((f + q, 112, f + q + 3, GY), fill=YEL)
    d.rectangle((f - 5, 104, f + 45, 121), fill=OUT)
    for i in range(12):
        for j in range(4): d.rectangle((f - 4 + i * 4, 105 + j * 4, f - 1 + i * 4, 108 + j * 4), fill=WHITE if (i + j) % 2 else OUT)
def pagar(d, x, c):
    if -10 < x < W + 10:
        l = mix(c, WHITE, .4); d.rectangle((x - 6, 60, x + 6, GY), fill=OUT); d.rectangle((x - 5, 60, x + 5, GY), fill=c); d.rectangle((x - 5, 60, x - 3, GY), fill=l); [d.line((x - 5, y, x + 5, y), fill=mix(c, OUT, .5)) for y in range(66, GY, 14)]; d.rectangle((x - 9, GY - 5, x + 9, GY + 2), fill=OUT); d.rectangle((x - 8, GY - 4, x + 8, GY + 1), fill=l)
