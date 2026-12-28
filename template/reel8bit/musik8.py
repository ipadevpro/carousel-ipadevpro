"""Musik chiptune EDM 128 BPM, 28 detik.  Dipakai <episode>/musik.py: from musik8 import *; efek...; selesai(__file__, nada, geser)
Ketukan besar (potong adegan di sini): 4.8 | 12.3 DROP | 16.05 | 17.93 | 19.8 | 21.68 | 23.55 jeda | 25.42 | 27.3 akhir"""
import os, wave
import numpy as np
SR, DUR = 48000, 28
N = SR * DUR; music = np.zeros(N); fx = np.zeros(N); rng = np.random.RandomState(1)
f = lambda m: 440 * 2 ** ((m - 69) / 12)
def add(b, t, s):
    i = int(t * SR); s = s[:max(0, N - i)]; b[i:i + len(s)] += s
def tone(fr, d, v, duty=.5, tri=False, fr2=None, dec=5.0):
    n = int(d * SR); x = np.arange(n) / SR
    ph = np.cumsum(np.geomspace(fr, fr2 or fr, n)) / SR % 1
    w = 4 * abs(ph - .5) - 1 if tri else np.where(ph < duty, 1., -1.) - (2 * duty - 1)
    return w * v * np.exp(-dec * x / d) * np.minimum(1, x / .003) * np.minimum(1, (d - x) / .006)
def noise(d, v, hold=1, dec=6.0):
    n = int(d * SR); s = rng.uniform(-1, 1, n // hold + 1).repeat(hold)[:n]
    return s * v * np.exp(-dec * np.arange(n) / n)
BT = 60 / 128; BAR = 4 * BT; T0 = 12.3 - 6 * BAR; ST = BT / 4
dr, bs, ld, pad = [np.zeros((N, 2)) for _ in range(4)]
def ad(buf, t, s, v=1., pan=0.):
    i = int(round(t * SR))
    if i < 0: s = s[-i:]; i = 0
    s = s[:max(0, N - i)]; buf[i:i + len(s), 0] += s * v * (1 - max(0, pan)); buf[i:i + len(s), 1] += s * v * (1 + min(0, pan))
def lp(x, fc):    # low-pass lewat FFT
    X = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(X / (1 + (q / fc)**4), len(x))
def hp(x, fc): return x - lp(x, fc)
n = int(.34 * SR); x = np.arange(n) / SR
KICK = np.tanh(2.6 * np.sin(2 * np.pi * np.cumsum(47 + 190 * np.exp(-x * 38)) / SR) * np.exp(-x * 9)) * np.minimum(1, (.34 - x) / .02); KICK[:240] += rng.uniform(-.5, .5, 240) * np.linspace(1, 0, 240)
KLP = lp(np.pad(KICK, 2000), 160)[2000:-2000]
c = rng.uniform(-1, 1, int(.22 * SR)); cx = np.arange(len(c)) / SR
CLAP = hp(c, 900) * (np.exp(-cx * 22) + .7 * np.exp(-((cx - .012) / .004)**2) + .6 * np.exp(-((cx - .024) / .004)**2)) * .8
SN = lambda d=.10: hp(rng.uniform(-1, 1, int(d * SR)), 700) * np.exp(-np.arange(int(d * SR)) / SR * 30) + tone(210, d, .5, tri=True, fr2=140)
hh = hp(rng.uniform(-1, 1, int(.2 * SR)), 6500); hx = np.arange(len(hh)) / SR; HAT, OPEN = hh * np.exp(-hx * 75), hh * np.exp(-hx * 17)
def saw(fr, d, v, det=(-.12, 0, .11), dec=2.):
    n = int(d * SR); x = np.arange(n) / SR; w = sum(2 * ((fr * 2 ** (q / 12) * x + i * .37) % 1) - 1 for i, q in enumerate(det)) / len(det)
    return w * v * np.exp(-dec * x / d) * np.minimum(1, x / .003) * np.minimum(1, (d - x) / .01)
def bass(m, d, v=.5):   # pluk square + sub
    s = tone(f(m), d, v, .3, dec=2.2) ; k = np.exp(-np.arange(len(s)) / SR * 14); return lp(s, 420) * 1.1 + lp(s, 2600) * k * .8 + tone(f(m), d, v * .8, tri=True, dec=1.2)
# dua suasana; geser = naik/turun nada (semiton) supaya tiap episode terdengar beda
CH_G = [(50, 53, 57), (46, 50, 53), (53, 57, 60), (48, 52, 55)]      # Dm Bb F C
RIFF_G = [(0, 74), (3, 77), (6, 81), (8, 79), (10, 77), (12, 74), (14, 77)], [(0, 74), (3, 77), (6, 82), (8, 81), (10, 77), (12, 81), (14, 82)], \
       [(0, 84), (3, 81), (6, 77), (8, 81), (10, 84), (12, 86), (14, 84)], [(0, 79), (3, 76), (6, 84), (8, 82), (10, 79), (12, 76), (13, 77), (14, 79), (15, 81)]
CH_T = [(45, 52, 60), (53, 57, 60), (48, 52, 55), (43, 50, 59)]      # Am F C G
RIFF_T = [(0, 81), (2, 84), (3, 88), (6, 86), (8, 84), (11, 81), (14, 79)], [(0, 81), (2, 84), (3, 89), (6, 88), (8, 84), (11, 86), (14, 84)], \
       [(0, 88), (3, 86), (4, 84), (7, 79), (8, 84), (11, 86), (14, 88)], [(0, 86), (3, 83), (6, 79), (8, 83), (10, 86), (12, 88), (13, 86), (14, 83), (15, 79)]
NADA = {'gelap': dict(CH=CH_G, RIFF=RIFF_G, jeda=(46, 58, 62, 65, 69), akhir=(50, 57, 62, 65, 69, 74)), 'terang': dict(CH=CH_T, RIFF=RIFF_T, jeda=(45, 57, 60, 64, 69), akhir=(45, 57, 60, 64, 69, 76))}
R_ = np.random.default_rng(4)
def ting(t, m, v=.10): add(fx, t, tone(f(m), .16, v, .5, dec=5))
kicks = []
def kick(t, v=1.): ad(dr, t, KICK, v); kicks.append(t)
def bar(i, mode):
    t = T0 + i * BAR; c = CH[i % 4]
    if mode == 'intro':
        for k in range(4): ad(dr, t + k * BT, KLP, .75); ad(dr, t + k * BT + BT / 2, HAT, .16)
    if mode in ('groove', 'drop', 'end'):
        full = mode != 'groove'
        for k in range(4):
            kick(t + k * BT); ad(dr, t + (k + .5) * BT, OPEN, .30 if full else .2)
            if k % 2: ad(dr, t + k * BT, CLAP, .62)
        if full: kick(t + 3.75 * BT, .55) if i % 2 else ad(dr, t + 3.5 * BT, SN(), .35)
        for s in range(16): ad(dr, t + s * ST, HAT, (.20 if s % 4 == 2 else .11) * (1.25 if full else 1), .4 if s % 2 else -.4)
        pat = (2, 3, 6, 7, 10, 11, 14, 15) if full else (2, 6, 10, 14)
        for s in pat: ad(bs, t + s * ST, bass(c[0] - 12 + (12 if s % 8 == 7 else 0), ST * (1.0 if full else 1.7)), .62)
        for s in (0, 3, 6, 10, 12): [ad(pad, t + s * ST, saw(f(m + 12), ST * 1.8, .10 if full else .055), 1, p) for m, p in zip(c, (-.6, 0, .6))]
        for s in range(16): ad(ld, t + s * ST, tone(f(c[(s * 2) % 3] + 24 + 12 * (s % 4 == 3)), ST * .8, .05, .125), 1, .7 if s % 2 else -.7)
        if full:
            for s, m in RIFF[i % 4]: d = ST * 2.2; ad(ld, t + s * ST, tone(f(m), d, .15, .5, dec=2.4) + saw(f(m), d, .15) + tone(f(m + 12), d, .05, .25, dec=3)); ad(ld, t + (s + 3) * ST, tone(f(m), d, .035, .25, dec=3), 1, .8)
        elif i >= 3:
            for s, m in RIFF[i % 4][::2]: ad(ld, t + s * ST, tone(f(m), ST * 1.8, .10, .25, dec=3))
    if mode == 'build':
        for k in range(4): kick(t + k * BT, .8) if k < 2 else None
        s = 0.
        while s < BAR - .5 * BT: ad(dr, t + s, SN(.09), .18 + .42 * (s / BAR)); s += BT / 2 if s < BT * 2 else BT / 4 if s < BT * 3 else BT / 8
        d = BAR - .5 * BT; q = hp(rng.uniform(-1, 1, int(d * SR)), 1500); ad(pad, t, q * np.linspace(0, 1, len(q))**2 * .26); ad(pad, t, tone(f(62 + GESER), d, .13, .25, fr2=f(86 + GESER), dec=-.6) * .6)
def crash(t, v=.35): q = hp(rng.uniform(-1, 1, int(1.6 * SR)), 3500); ad(pad, t, q * np.exp(-np.arange(len(q)) / SR * 2.6), v)
def riser(t, d, v=.16): q = hp(rng.uniform(-1, 1, int(d * SR)), 1200); ad(pad, t, q * np.linspace(0, 1, len(q))**2, v)
def selesai(berkas, nada='terang', geser=0):
    """rakit musik + efek -> musik.wav di folder episode"""
    global CH, RIFF, GESER; N_ = NADA[nada]; GESER = geser; CH = [tuple(m + geser for m in c) for c in N_['CH']]; RIFF = [[(s, m + geser) for s, m in r] for r in N_['RIFF']]; keluar = os.path.join(os.path.dirname(os.path.abspath(berkas)), 'musik.wav')
    for i, m in enumerate(['intro', 'intro', 'groove', 'groove', 'groove', 'build', 'drop', 'drop', 'drop', 'drop', 'drop', 'drop', 'break', 'end']): bar(i, m)
    for k in range(2): ad(dr, T0 - BAR / 2 + k * BT, KLP, .6)
    for s in range(int(4.8 / ST)): ad(ld, 4.8 - (s + 1) * ST, tone(f(CH[(s // 16) % 4][s % 3] + 24), ST * .8, .05, .125), 1, .6 if s % 2 else -.6)
    riser(3.0, 1.75); crash(4.8, .22); crash(12.3, .42); crash(19.8, .25); crash(25.425, .32); riser(24.0, 1.4, .2)
    for m, p in zip([m + GESER for m in N_['jeda']], (0, -.5, .5, -.3, .3)): ad(pad, 23.55, saw(f(m), BAR, .09, dec=1.2), 1, p)
    for k in range(8): ad(dr, 24.49 + k * BT / 4 , SN(.08), .14 + .04 * k)
    kick(27.3, 1.); crash(27.3, .3)
    for m in [m + GESER for m in N_['akhir']]: ad(ld, 27.3, saw(f(m), .68, .10, dec=2.5))
    duck = np.ones(N)          # sidechain: semua "memompa" mengikuti kick
    for t in kicks:
        i = int(t * SR); k = int(.26 * SR); e = np.linspace(0, 1, k)**1.4; duck[i:i + k] = np.minimum(duck[i:i + k], (.22 + .78 * e)[:max(0, N - i)])
    fxs = np.stack([fx, fx], 1) * .62 * (.55 + .45 * duck[:, None])
    mix = dr * .95 + (bs * 1.0 + ld * .95 + pad) * duck[:, None] + fxs
    mix = np.stack([hp(mix[:, i], 28) for i in (0, 1)], 1)
    tt = np.arange(N) / SR; mix *= np.interp(tt, [0, 4.79, 4.8, 10.4, 12.29, 12.3, 23.5, 23.56, 25.4, 25.42], [.95, .95, .68, .68, .95, 1, 1, 2.0, 2.0, 1])[:, None]
    x = np.tanh(1.15 * mix); x *= .62 / abs(x).max(); k = int(.12 * SR); x[-k:] *= np.linspace(1, 0, k)[:, None]
    with wave.open(keluar, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype('<i2').tobytes())
    seg = lambda a, b: 20 * np.log10(np.sqrt((x[int(a * SR):int(b * SR)]**2).mean()) + 1e-9)
    print('RMS dB intro %.1f | groove %.1f | build %.1f | DROP %.1f | break %.1f | akhir %.1f' % (seg(0, 4.8), seg(4.8, 10.4), seg(10.4, 12.3), seg(12.3, 23.5), seg(23.5, 25.4), seg(25.4, 27.3)))
