"""13 gaya musik chiptune yang benar-benar berbeda (irama, alat, tangga nada, melodi), semuanya 28 detik dan jatuh di titik potong adegan yang sama.
Di musik.py: from musik8 import *; from sfx import efek; from gaya import selesai; ... efek ...; selesai(__file__, 'koplo')
Gaya: koplo sirkus synthwave laut funk tegang kotakmusik rock mars surf gamelan chacha ska   |   python3 gaya.py = uji kemiripan antar-gaya"""
import os, wave
import numpy as np
from musik8 import SR, DUR, N, fx, lp, hp, tone, noise
BAR = 1.875; T0 = 12.3 - 6 * BAR; rg = np.random.default_rng(8); hz = lambda m: 440 * 2 ** ((m - 69) / 12)
SK = dict(mayor=(0, 2, 4, 5, 7, 9, 11), minor=(0, 2, 3, 5, 7, 8, 10), harmoni=(0, 2, 3, 5, 7, 8, 11), dorian=(0, 2, 3, 5, 7, 9, 10), frigia=(0, 1, 3, 5, 7, 8, 10), lydia=(0, 2, 4, 6, 7, 9, 11), mixo=(0, 2, 4, 5, 7, 9, 10), pelog=(0, 1, 3, 7, 8))
# ---- alat musik
def env(n, d, a=.004, r=.02, dec=0): x = np.arange(n) / SR; return np.minimum(1, x / a) * np.minimum(1, np.maximum(0, d - x) / r) * np.exp(-dec * x)
def osc(m, d, vib=0, bend=0):
    n = int(d * SR); x = np.arange(n) / SR; f = hz(m) * 2 ** ((vib * np.sin(2 * np.pi * 5.6 * x) * np.minimum(1, x / .18) - bend * np.exp(-x * 28)) / 12); return n, x, np.cumsum(f) / SR
def pulsa(m, d, duty=.25, dec=2, vib=0, bend=0): n, x, p = osc(m, d, vib, bend); return (np.where(p % 1 < duty, 1., -1.) - (2 * duty - 1)) * env(n, d, dec=dec) * .6
def suling(m, d): n, x, p = osc(m, d, .35, .9); return (np.sin(2 * np.pi * p) + .25 * np.sin(4 * np.pi * p) + .10 * np.sin(6 * np.pi * p) + .05 * rg.uniform(-1, 1, n)) * env(n, d, .02, .05) * .9
def siul(m, d): n, x, p = osc(m, d, .25, .3); return np.sin(2 * np.pi * p) * env(n, d, .015, .05)
def lonceng(m, d, k=3.5): n, x, p = osc(m, max(d, .9)); D = max(d, .9); return (np.sin(2 * np.pi * p + 1.6 * np.exp(-x * 6) * np.sin(2 * np.pi * k * p)) + .3 * np.sin(4 * np.pi * p) * np.exp(-x * 5)) * env(n, D, .002, .1, 3.2)
def saron(m, d): n, x, p = osc(m, .8); return (np.sin(2 * np.pi * p) + .55 * np.sin(2 * np.pi * 2.76 * p) * np.exp(-x * 9) + .3 * np.sin(2 * np.pi * 5.4 * p) * np.exp(-x * 22)) * env(n, .8, .001, .1, 4.5)
def petik(m, d, redam=.5):
    P = int(SR / hz(m)); n = int(max(d, .5) * SR); b = lp(rg.uniform(-1, 1, P * 2), 5200)[:P]; o = np.zeros(n + P); o[:P] = b
    for i in range(P, n, P): seg = o[i - P:i]; o[i:i + P] = (.996 - .012 * redam) * (.5 * seg + .5 * np.roll(seg, 1))
    return o[:n] * env(n, n / SR, .001, .05) * 1.5
def gitar(m, d): n = int(d * SR); x = np.arange(n) / SR; s = sum(((hz(m + k) * x) % 1) * 2 - 1 for k in (0, 7, 12)); return lp(np.tanh(3.2 * s), 3600) * env(n, d, .003, .03, 1.2) * .75
def saw3(m, d, dec=1.5): n = int(d * SR); x = np.arange(n) / SR; return sum(((hz(m + q) * x + i * .3) % 1) * 2 - 1 for i, q in enumerate((-.1, 0, .1))) / 3 * env(n, d, .006, .03, dec)
def pad(m, d): return lp(saw3(m, d, .2), 1500) * np.minimum(1, np.arange(int(d * SR)) / SR / .25)
def organ(m, d): n, x, p = osc(m, d); return sum(a * np.sin(2 * np.pi * k * p) for k, a in ((1, .6), (2, .5), (3, .25), (4, .2))) * env(n, d, .004, .02)
def tuba(m, d): n, x, p = osc(m, d, 0, .6); return lp(np.where(p % 1 < .42, 1., -1.), 520) * env(n, d, .012, .04, 2) * 1.2
def bas(m, d, terang=900): n = int(d * SR); s = tone(hz(m), d, 1, .35, dec=1.5); return lp(s, terang)[:n] * .8 + tone(hz(m), d, .7, tri=True, dec=1)
def slap(m, d): s = bas(m, d, 2600); k = np.exp(-np.arange(len(s)) / SR * 40); return s + hp(rg.uniform(-1, 1, len(s)), 2500) * k * .5
def sub(m, d): n, x, p = osc(m, d); return np.sin(2 * np.pi * p) * env(n, d, .01, .06, .5) * 1.2
# ---- drum
def D_(f0, f1, d, k, nz=0, fc=900): n = int(d * SR); x = np.arange(n) / SR; return (np.sin(2 * np.pi * np.cumsum(f1 + (f0 - f1) * np.exp(-x * k)) / SR) + nz * hp(rg.uniform(-1, 1, n), fc)) * env(n, d, .001, .02, 5 / d)
def Z_(d, fc, dec): n = int(d * SR); return hp(rg.uniform(-1, 1, n), fc) * np.exp(-np.arange(n) / SR * dec)
DR = dict(K=np.tanh(2.2 * D_(210, 48, .30, 38)), k=D_(140, 55, .22, 30), S=Z_(.20, 1100, 20) * .9 + D_(230, 150, .20, 20) * .6, s=Z_(.10, 1800, 45) * .5, C=Z_(.24, 900, 19), h=Z_(.05, 7000, 90) * .6, H=Z_(.22, 6500, 15) * .6, r=Z_(.35, 5200, 9) * .35,
          D=np.tanh(1.6 * D_(130, 74, .34, 13)), d=D_(260, 175, .16, 25), T=D_(620, 430, .09, 40, .7, 1800), t=D_(700, 520, .06, 50, .4, 2200) * .55, G=sum(np.sin(2 * np.pi * f * np.arange(int(2.6 * SR)) / SR) * a for f, a in ((92, 1), (139, .5), (187, .35), (251, .2))) * np.exp(-np.arange(int(2.6 * SR)) / SR * 1.5),
          w=D_(1250, 1150, .07, 10), b=(tone(562, .18, .5, .5) + tone(845, .18, .4, .5)), g=np.concatenate([Z_(.022, 3000, 30) * .5 for _ in range(7)]), m=Z_(.08, 3500, 35) * .45 + D_(2100, 1800, .08, 10) * .15, M=(D_(410, 390, .5, 5) + D_(1130, 1090, .5, 5) * .6 + Z_(.5, 3000, 14) * .5), o=D_(170, 85, .3, 16), c=Z_(1.4, 3800, 3) * .7, B=Z_(.12, 5000, 18) * .35)
# ---- gaya: st = langkah per birama; drum[pelan, groove, puncak]; bas/iring/arp = pola; mel = 8 birama 'langkah:derajat:panjang'
G = {
'koplo': dict(sk='harmoni', root=57, st=16, pr=(0, 3, 4, 0, 5, 3, 4, 4), bas=(bas, '0:0:2 3:0:1 6:4:2 8:0:2 11:0:1 14:4:2', .42), iring=(organ, '2 6 10 14', 1, .10), lead=(suling, 12, .30), sec=(organ, 12, .10),
    drum=('D..D..D.D..D..D.|..t...t...t...t.', 'D..D..D.D..D..D.|..T..tT...T.tTT.|h.h.h.h.h.h.h.h.', 'D..D.DD.D..D.DDD|..T.tTT.t.T.tTTT|hhhhhhhhhhhhhhhh|K.......K.......'),
    mel='0:4:2 2:4:1 3:5:1 4:4:2 6:3:2 8:4:4 12:7:2 14:6:2/0:5:2 2:5:1 3:6:1 4:5:2 6:4:2 8:3:6 14:2:2/0:3:2 2:3:1 3:4:1 4:3:2 6:2:2 8:1:2 10:2:2 12:3:4/0:4:2 2:3:2 4:2:2 6:1:2 8:0:6 14:2:1 15:3:1/0:7:3 3:8:1 4:9:2 6:8:2 8:7:4 12:6:2 14:7:2/0:8:3 3:7:1 4:6:2 6:5:2 8:4:6 14:3:2/0:5:2 2:4:2 4:3:2 6:4:2 8:5:2 10:6:2 12:7:4/0:8:2 2:7:2 4:6:2 6:4:2 8:7:8'),
'sirkus': dict(sk='mayor', root=60, st=16, pr=(0, 0, 4, 4, 4, 4, 0, 0), bas=(tuba, '0:0:3 4:4:3 8:0:3 12:4:3', .55), iring=(organ, '2 6 10 14', 1.2, .13), lead=(lambda m, d: pulsa(m, d, .12, 1.5, .5), 12, .34), sec=(lonceng, 24, .10),
    drum=('k...k...k...k...|..s...s...s...s.', 'k...k...k...k...|..S...S...S...S.|..h...h...h...h.', 'K...K...K...K...|..S...S...S...SS|H...H...H...H...'),
    mel='0:4:1 1:3:1 2:4:1 3:5:1 4:4:2 6:2:2 8:0:2 10:2:2 12:4:3/0:7:1 1:6:1 2:7:1 3:8:1 4:7:2 6:4:2 8:2:6/0:5:1 1:4:1 2:5:1 3:6:1 4:5:2 6:3:2 8:1:2 10:3:2 12:5:3/0:8:1 1:7:1 2:8:1 3:9:1 4:8:2 6:6:2 8:4:6/0:6:2 2:6:1 3:6:1 4:8:2 6:6:2 8:5:2 10:3:2 12:1:3/0:4:1 1:5:1 2:6:1 3:7:1 4:8:4 8:6:4 12:4:3/0:9:2 2:7:2 4:4:2 6:7:2 8:9:2 10:7:2 12:4:3/0:2:1 1:3:1 2:4:1 3:6:1 4:7:4 8:7:2 12:7:3'),
'synthwave': dict(sk='minor', root=52, st=16, pr=(0, 5, 2, 6, 0, 5, 3, 4), bas=(bas, '0:0:1.6 2:0:1.6 4:0:1.6 6:0:1.6 8:0:1.6 10:0:1.6 12:0:1.6 14:7:1.6', .40), pad=.16, arp=(lambda m, d: pulsa(m, d, .25, 6), '0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15', 24, .10), lead=(lambda m, d: saw3(m, d, .5), 12, .36), gema=.28,
    drum=('k.......k.......', 'K.......K.......|....C.......C...|h.h.h.h.h.h.h.h.', 'K..K....K.K.....|....C.......C..C|hhHhhhHhhhHhhhHh'),
    mel='0:4:6 6:7:6 12:6:4/0:5:8 8:4:8/0:2:6 6:4:6 12:8:4/0:8:12 12:6:4/0:9:6 6:8:6 12:7:4/0:7:8 8:5:4 12:4:4/0:3:4 4:5:4 8:7:8/0:8:8 8:6:8'),
'laut': dict(sk='dorian', root=50, st=12, pr=(0, 0, 3, 3, 0, 6, 3, 0), bas=(sub, '0:0:7 8:4:4', .50), pad=.24, arp=(lambda m, d: lonceng(m, d, 2), '0 2 4 6 8 10', 24, .15), lead=(siul, 12, .26), gema=.42,
    drum=('o...........', 'o.....o.....|...w.....w..', 'D..o..D..o.o|...s.....s..|B.BB.BB.BB.B|..w....w....'),
    mel='0:4:6 6:7:5/0:6:4 4:4:8/0:5:6 6:9:5/0:8:3 3:7:9/0:4:3 3:6:3 6:7:6/0:8:6 6:6:6/0:9:4 4:7:4 8:5:4/0:4:12'),
'funk': dict(sk='dorian', root=52, st=16, sw=.16, pr=(0, 0, 3, 3, 0, 0, 3, 4), bas=(slap, '0:0:1 3:0:1 4:7:1 6:6:1 7:7:1 10:0:2 13:4:1 14:6:1', .46), iring=(lambda m, d: pulsa(m, d, .5, 14), '2 5 7 10 13', .8, .13), lead=(lambda m, d: pulsa(m, d, .25, 3, .2, 1), 12, .30),
    drum=('....w.....w.w...|h...h...h...h...', 'K..K..K...K.....|....S.......S...|h.hhh.hhh.hhh.hh', 'K..K..K.K.K..K..|....S..s.s..S..s|hhHhhhhHhhHhhhHh|w..w..w...w.w...'),
    mel='2:4:1 3:6:1 5:7:2 10:6:1 11:4:1 13:3:2/0:4:2 6:2:1 7:3:1 8:4:4/2:5:1 3:7:1 5:8:2 10:7:1 11:5:1 13:4:2/0:5:2 3:4:1 4:3:1 6:2:2 10:0:4/0:7:1 2:7:1 3:9:2 6:7:1 7:6:1 10:7:3/0:9:1 2:9:1 3:11:2 6:9:1 7:8:1 10:7:3/2:5:1 3:5:1 5:7:1 6:8:2 10:9:2 13:8:2/0:8:1 1:9:1 2:11:4 8:8:1 9:7:1 10:6:4'),
'tegang': dict(sk='frigia', root=48, st=16, pr=(0, 0, 1, 0, 0, 5, 1, 1), bas=(lambda m, d: bas(m, d, 1500), '0:0:1 1:0:1 3:0:1 4:0:1 6:1:1 7:0:1 8:0:1 9:0:1 11:0:1 12:3:1 14:1:1 15:0:1', .42), pad=.12, lead=(lambda m, d: pulsa(m, d, .5, .8, .15), 24, .20), arp=(lambda m, d: tone(hz(m), .05, .8, .5), '0 3 6 9 12 14', 24, .10),
    drum=('k.....k.........|............M...', 'K.....K...K.....|....S.......S...|hhhhhhhhhhhhhhhh', 'K.K...K..K..K...|....S..S....S.SS|h.hh.hh.h.hh.hhh|M.......M.......'),
    mel='0:7:3 3:8:3 6:7:2 8:7:8/0:4:3 3:5:3 6:4:2 8:3:8/0:8:3 3:7:3 6:8:2 8:10:8/0:7:4 4:5:4 8:4:8/0:11:2 4:11:2 8:12:2 12:11:3/0:9:2 4:9:2 8:8:2 12:7:3/0:8:1 2:8:1 4:8:1 6:8:1 8:10:1 10:10:1 12:11:3/0:12:8 8:8:8'),
'kotakmusik': dict(sk='lydia', root=60, st=12, pr=(0, 1, 0, 4, 5, 1, 3, 4), bas=(sub, '0:0:4', .40), iring=(lambda m, d: petik(m, d), '4 8', 3, .18), lead=(lonceng, 12, .36), sec=(lonceng, 24, .12), gema=.30,
    drum=('B...B...B...', 'k...........|....t...t...|B.B.B.B.B.B.', 'K.....k.....|....s...s...|BBBBBBBBBBBB|........w.w.'),
    mel='0:4:4 4:2:2 6:3:2 8:4:4/0:5:4 4:3:4 8:1:4/0:7:4 4:4:2 6:5:2 8:7:4/0:8:8 8:6:4/0:9:2 2:8:2 4:7:4 8:5:4/0:8:2 2:7:2 4:5:4 8:3:4/0:5:4 4:7:4 8:10:4/0:8:4 4:6:4 8:4:4'),
'rock': dict(sk='minor', root=52, st=16, pr=(0, 0, 5, 6, 0, 2, 5, 6), bas=(lambda m, d: bas(m, d, 1200), '0:0:1.8 2:0:1.8 4:0:1.8 6:0:1.8 8:0:1.8 10:0:1.8 12:0:1.8 14:0:1.8', .34), riff=(gitar, '0:0:1.6 2:0:.8 3:0:.8 4:0:1.6 6:3:1.6 8:0:1.6 10:0:.8 11:0:.8 12:4:1.6 14:3:1.6', .26), lead=(lambda m, d: pulsa(m, d, .25, 1, .3), 24, .24),
    drum=('K...K...K...K...|h.h.h.h.h.h.h.h.', 'K.K...K.K.K...K.|....S.......S...|H.H.H.H.H.H.H.H.', 'K.K.K.K.K.K.K.K.|..S...S...S...SS|H...H...H...H...'),
    mel='0:7:1 1:9:1 2:11:1 3:9:1 4:7:1 5:9:1 6:11:1 7:9:1 8:12:4 12:11:4/0:9:2 2:8:2 4:7:4 8:4:8/0:5:1 1:7:1 2:9:1 3:7:1 4:5:1 5:7:1 6:9:1 7:7:1 8:11:4 12:9:4/0:8:2 2:9:2 4:11:4 8:13:8/0:14:3 3:13:3 6:11:2 8:9:3 11:11:3 14:12:2/0:11:3 3:9:3 6:8:2 8:6:8/0:9:1 1:9:1 2:9:2 4:11:2 6:12:2 8:14:4 12:12:4/0:13:2 2:11:2 4:9:2 6:8:2 8:11:8'),
'mars': dict(sk='mayor', root=58, st=16, pr=(0, 0, 3, 4, 0, 5, 4, 0), bas=(tuba, '0:0:3 4:4:2 8:0:3 12:4:2', .48), iring=(organ, '4 12', 1.5, .08), lead=(siul, 24, .34), sec=(lonceng, 24, .16),
    drum=('k.......k.......|s...s.ss....s.ss', 'k...k...k...k...|S..sS.ssS..sS.ss', 'K...K...K...K...|S.ssS.ssS.ssSsss|c...............'),
    mel='0:0:2 3:0:1 4:2:2 6:4:2 8:4:3 11:2:1 12:4:3/0:7:3 3:6:1 4:5:2 6:4:2 8:2:6/0:3:2 3:3:1 4:5:2 6:7:2 8:7:3 11:5:1 12:7:3/0:8:2 2:7:2 4:6:2 6:5:2 8:4:6/0:7:3 3:7:1 4:9:2 6:7:2 8:4:3 11:4:1 12:7:3/0:9:3 3:8:1 4:7:2 6:5:2 8:9:6/0:8:3 3:8:1 4:6:2 6:4:2 8:8:2 10:9:2 12:8:3/0:7:3 3:4:1 4:2:2 6:4:2 8:7:7'),
'surf': dict(sk='mixo', root=52, st=12, pr=(0, 0, 3, 0, 4, 3, 0, 4), bas=(bas, '0:0:3 3:2:3 6:4:3 9:5:3', .44), iring=(lambda m, d: petik(m, d, 1), '2 5 8 11', 1, .16), lead=(petik, 12, .55), gema=.22,
    drum=('k.....k.....|r..r.rr..r.r', 'K..K..K..K..|...S.....S..|r..r.rr..r.r', 'K.KK..K.KK..|...S..s..S.s|r.rr.rr.rr.r|c...........'),
    mel='0:0:2 2:2:1 3:4:2 5:5:1 6:6:3 9:5:2 11:4:1/0:4:3 3:2:3 6:0:5/0:3:2 2:5:1 3:7:2 5:8:1 6:9:3 9:8:2 11:7:1/0:7:3 3:4:3 6:2:5/0:11:1 1:11:1 2:11:1 3:9:2 5:8:1 6:6:3 9:8:2/0:10:1 1:10:1 2:10:1 3:8:2 5:7:1 6:5:3 9:7:2/0:7:2 2:6:1 3:4:2 5:2:1 6:4:6/0:8:2 2:6:1 3:4:2 5:6:1 6:8:6'),
'gamelan': dict(sk='pelog', root=50, st=16, pr=(0, 0, 0, 0, 0, 0, 0, 0), bas=(sub, '0:0:7 8:3:6', .36), arp=(saron, '0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15', 24, .13), lead=(saron, 24, .34), sec=(suling, 12, .16), gema=.20, kunci=True,
    drum=('G...............|........d...d...', 'D.....d.D..d..d.|..t.t.....t.t..t|........w.......', 'D..d..D.D.dd..DD|..tT.tT..t.TtTtT|w...w...w...w...|k.......k.......'),
    mel='0:5:2 2:6:2 4:8:2 6:6:2 8:5:4 12:3:4/0:4:2 2:5:2 4:3:2 6:4:2 8:5:8/0:8:2 2:9:2 4:8:2 6:6:2 8:8:4 12:6:4/0:5:2 2:4:2 4:3:2 6:1:2 8:0:8/0:10:2 2:9:2 4:8:4 8:9:2 10:8:2 12:6:4/0:5:2 2:6:2 4:8:4 8:6:2 10:5:2 12:4:4/0:3:2 2:4:2 4:5:2 6:6:2 8:8:2 10:9:2 12:10:4/0:9:2 2:8:2 4:6:2 6:5:2 8:5:8'),
'chacha': dict(sk='harmoni', root=57, st=16, pr=(0, 3, 4, 0, 0, 3, 4, 4), bas=(bas, '0:0:3 6:4:2 8:0:2 12:2:2 14:4:2', .44), iring=(lambda m, d: petik(m, d), '0 3 4 7 10 11 14', 1.2, .17), lead=(lambda m, d: pulsa(m, d, .35, 1, .3), 12, .28),
    drum=('w..w..w...w.w...|b...b...b...b...', 'w..w..w...w.w...|b...b...b...b...|g.....h.g.....h.|............d.d.', 'w..w..w...w.w...|b...b...b...b...|g...g.h.g...g.h.|K.....K.K.....K.|...T......T.dddd'),
    mel='0:4:1.5 3:5:1 4:4:2 7:2:1 8:4:2 12:7:3/0:7:1.5 3:6:1 4:5:2 7:3:1 8:5:6/0:6:1.5 3:7:1 4:8:2 7:6:1 8:4:2 12:6:3/0:7:3 4:4:2 8:2:2 10:1:2 12:0:3/0:9:1 2:9:1 4:9:2 7:8:1 8:7:2 12:4:3/0:10:1 2:10:1 4:10:2 7:9:1 8:7:2 12:5:3/0:8:2 3:8:1 4:6:2 7:8:1 8:10:4 12:8:3/0:7:1 1:8:1 2:9:2 4:8:2 6:6:2 8:7:8'),
'ska': dict(sk='mayor', root=55, st=16, pr=(0, 5, 3, 4, 0, 5, 3, 4), bas=(bas, '0:0:1.8 2:2:1.8 4:4:1.8 6:5:1.8 8:4:1.8 10:2:1.8 12:0:1.8 14:-1:1.8', .42), iring=(gitar, '2 6 10 14', .7, .12), lead=(lambda m, d: saw3(m, d, 1.5), 12, .32), sec=(organ, 24, .05),
    drum=('....s.......s...|..h...h...h...h.', 'K...K...K...K...|....S.......S...|..H...H...H...H.', 'K...K...K.K.K...|....S.......S.ss|h.H.h.H.h.H.h.H.'),
    mel='0:4:2 3:4:1 4:5:2 6:4:2 8:2:2 11:4:1 12:7:3/0:7:2 3:7:1 4:9:2 6:7:2 8:5:6/0:3:2 3:3:1 4:5:2 6:7:2 8:9:2 11:8:1 12:7:3/0:8:2 2:6:2 4:4:2 6:6:2 8:8:6/0:11:1 2:11:1 4:9:2 6:8:2 8:7:4 14:7:1 15:8:1/0:9:3 4:7:3 8:5:3 12:4:3/0:3:1 1:5:1 2:7:2 4:5:1 5:7:1 6:9:2 8:10:3 12:9:3/0:8:1 2:8:1 4:8:1 6:9:1 8:8:2 10:6:2 12:4:3')}
def derajat(g, d): s = SK[g['sk']]; n = len(s); return g['root'] + 12 * (int(d) // n) + s[int(d) % n]
def rakit(nama, geser=0):
    g = G[nama]; st = g['st']; L = BAR / st; n5 = len(SK[g['sk']]); buf = {k: np.zeros((N, 2)) for k in ('dr', 'ms', 'ld')}; sw = g.get('sw', 0)
    def ad(b, t, s, v, pan=0.):
        i = int(round(t * SR)); s = s[-i:] if i < 0 else s; i = max(0, i); s = s[:max(0, N - i)]; buf[b][i:i + len(s), 0] += s * v * (1 - max(0, pan)); buf[b][i:i + len(s), 1] += s * v * (1 + min(0, pan))
    W = lambda i, s: T0 + i * BAR + (s + (sw if int(s) % 2 else 0)) * L
    tri = [0, 2, 4] if n5 == 7 else [0, 3, 5]; MEL = [[tuple(float(x) for x in q.split(':')) for q in b.split()] for b in g['mel'].split('/')]
    for i in range(-1, 14):
        m = 'intro' if i < 2 else 'groove' if i < 5 else 'isi' if i == 5 else 'puncak' if i < 12 else 'jeda' if i == 12 else 'akhir'; r = g['pr'][i % 8]; E = dict(intro=1, groove=1, isi=1, puncak=2, jeda=-1, akhir=2)[m]; ch = [r + q for q in tri]; ok = lambda s: W(i, s) > .02 and not (m == 'akhir' and s >= st)
        if E >= 0:
            for k, P in enumerate(g['drum'][E].split('|')):
                for s, c in enumerate(P):
                    if c != '.' and ok(s) and not (m == 'isi' and s >= st * .5): ad('dr', W(i, s), DR[c], {'h': .20, 'H': .34, 'B': .5, 'r': .5, 'c': .3, 'G': .30, 'M': .22, 'b': .16, 'w': .26, 'g': .5}.get(c, .60) * (.92 + .16 * rg.random()), .3 * ((k % 3) - 1) if c in 'hHBrwbgtT' else 0)
        if m == 'isi':      # isian menuju puncak: makin rapat
            for s in np.concatenate([np.arange(st * .5, st * .75, 1), np.arange(st * .75, st * .94, .5)]): ad('dr', W(i, s), DR['S' if nama not in ('koplo', 'gamelan', 'laut') else 'T' if nama != 'laut' else 'o'], .18 + .4 * (s / st - .5) * 2)
        if m == 'jeda':
            for q in ch: ad('ms', W(i, 0), (pad if g.get('pad') else organ if nama in ('koplo', 'sirkus', 'mars') else lonceng)(derajat(g, q) + 12 + geser, BAR * .9), .22, .3 * (q % 3 - 1))
            for s in range(st // 2, st): ad('dr', W(i, s), DR['s'], .15 + .5 * (s - st / 2) / st)
            continue
        f, P, v = g['bas']
        for q in P.split():
            s, d, l = map(float, q.split(':'))
            if ok(s) and (E > 0 or s == 0): ad('ms', W(i, s), f(derajat(g, r + d) - 24 + (12 if g['root'] < 54 else 0) + geser, l * L * .95), v * (1 if E else .7))
        if 'riff' in g and E > 0:
            f, P, v = g['riff']; [ad('ms', W(i, s), f(derajat(g, r + d) - 12 + geser, l * L), v, -.25) for q in P.split() for s, d, l in (map(float, q.split(':')),) if ok(s)]
        if 'iring' in g:
            f, P, l, v = g['iring']; [ad('ms', W(i, float(s)), f(derajat(g, q) + (0 if g['root'] > 54 else 12) + geser, l * L), v * (1 if E else .7), .35) for s in P.split() if ok(float(s)) for q in ch]
        if g.get('pad'): [ad('ms', max(.0, W(i, 0)), pad(derajat(g, q) + geser + 12, BAR * 1.02), g['pad'] * (.7 + .15 * E), .5 * (k - 1)) for k, q in enumerate(ch)]
        if 'arp' in g:
            f, P, o, v = g['arp']; sel = ch + [ch[1] + n5 - 0, ch[2], ch[1]]
            for k, s in enumerate(P.split()):
                s = float(s)
                if ok(s): q = [(3, 4, 6, 4, 5, 6, 8, 6)[(k + i) % 8], (5, 3, 6, 5, 8, 6, 5, 4)[k % 8]][i % 2] if g.get('kunci') else sel[k % len(sel)]; ad('ms', W(i, s), f(derajat(g, q) + o - 12 + geser, L * 1.4), v * (.8 + .2 * E), .5 if k % 2 else -.5)
        if E > 0 or i in (0, 1):
            f, o, v = g['lead']
            for s, d, l in MEL[(i - 2) % 4 if m in ('groove', 'isi') else (i - 6) % 8 if m == 'puncak' else 7 if m == 'akhir' else i]:
                if not ok(s) or (E == 0 and s % (st // 4)): continue
                if n5 == 7 and (l >= 3 or s % (st // 4) == 0): d = min((q + 7 * k for q in ch for k in (-1, 0, 1, 2)), key=lambda q: (abs(q - d), q))      # nada panjang jatuh di nada akor
                if m == 'akhir' and s > st * .5: continue
                ad('ld', W(i, s), f(derajat(g, d) + o + geser, max(.09, l * L * .95)), v * (.55 if E == 0 else .75 if E == 1 else 1))
                if 'sec' in g and E == 2: f2, o2, v2 = g['sec']; ad('ld', W(i, s), f2(derajat(g, d) + o2 + geser, max(.09, l * L * .9)), v2, -.4)
        if m == 'akhir': [ad('ms', 27.3, (lonceng if nama in ('kotakmusik', 'laut', 'gamelan') else organ)(derajat(g, q) + 12 + geser, .65), .22) for q in [x + (g['pr'][0] - r) for x in ch] + [n5]]; ad('dr', 27.3, DR['K'], .7); ad('dr', 27.3, DR['c'], .3)
    for t, v in ((4.8, .16), (12.3, .34), (19.8, .16), (25.425, .28)): ad('dr', t, DR['c' if nama != 'gamelan' else 'G'], v)
    if g.get('gema'):
        asli = buf['ld'].copy()
        for k in (1, 2, 3): q = int(k * 3 * BAR / 16 * SR); buf['ld'][q:] += (asli if k % 2 == 0 else asli[:, ::-1])[:N - q] * g['gema'] ** k * 1.6
    return buf
def selesai(berkas, nama, geser=0, efek_v=.62):
    b = rakit(nama, geser); rms = lambda x: np.sqrt((x[int(12.3 * SR):int(23.5 * SR)]**2).mean()) + 1e-9
    m = b['dr'] / rms(b['dr']) * .17 + b['ms'] / rms(b['ms']) * .17 + b['ld'] / rms(b['ld']) * .155; R0 = rms(m); [m.__setitem__(slice(int(a * SR), int(c * SR)), m[int(a * SR):int(c * SR)] * min(2.2, k * R0 / (np.sqrt((m[int(a * SR):int(c * SR)]**2).mean()) + 1e-9))) for a, c, k in ((0, 4.8, .82), (4.8, 10.4, .78), (10.4, 12.3, .85), (25.42, 27.28, .95))]; kuat = lp(abs(fx), 6); m *= (1 - .38 * np.clip(kuat / .18, 0, 1))[:, None]      # musik merunduk saat efek berbunyi
    m = m + np.stack([fx, fx], 1) * efek_v; m = np.stack([hp(m[:, i], 30) for i in (0, 1)], 1); t = np.arange(N) / SR; m *= np.interp(t, [0, 4.79, 4.8, 12.29, 12.3, 23.5, 23.56, 25.4, 25.42], [1.0, 1.0, .9, .95, 1.05, 1.05, 1.5, 1.5, 1.05])[:, None]
    x = np.tanh(1.5 * m); x *= .57 / np.sort(abs(x).ravel())[-400]; x = x.clip(-.60, .60); k = int(.12 * SR); x[-k:] *= np.linspace(1, 0, k)[:, None]; out = os.path.join(os.path.dirname(os.path.abspath(berkas)), 'musik.wav')
    with wave.open(out, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype('<i2').tobytes())
    print(nama, 'RMS dB', ' '.join('%s %.1f' % (q, 20 * np.log10(np.sqrt((x[int(a * SR):int(c * SR)]**2).mean()) + 1e-9)) for q, a, c in (('intro', 0, 4.8), ('groove', 4.8, 10.4), ('puncak', 12.3, 23.5), ('akhir', 25.4, 27.3))))
if __name__ == '__main__':
    import sys, time; F = {}; t0 = time.time()
    for n in G: b = rakit(n); x = sum(v / (np.sqrt((v**2).mean()) + 1e-9) for v in b.values()).mean(1); F[n] = x; print(n, 'puncak nilai', round(abs(x).max(), 1), 'NaN' if np.isnan(x).any() else '', round(time.time() - t0, 1))
    def ciri(x):      # irama (energi 3 pita per 1/48 birama, dirata-rata) + warna nada
        s = x[int(12.3 * SR):int(12.3 * SR) + int(6 * BAR * SR)]; h = int(BAR * SR / 48); R = []
        for lo, hi in ((20, 160), (160, 2000), (2000, 16000)): q = hp(lp(s, hi), lo); e = np.array([np.sqrt((q[i * h:(i + 1) * h]**2).mean()) for i in range(48 * 6)]).reshape(6, 48).mean(0); R.append((e - e.mean()) / (np.linalg.norm(e - e.mean()) + 1e-9))
        X = np.abs(np.fft.rfft(s * np.hanning(len(s)))); f = np.fft.rfftfreq(len(s), 1 / SR); k = (f > 100) & (f < 2000); p = np.round(12 * np.log2(f[k] / 440)).astype(int) % 12; c = np.bincount(p, X[k]**2, 12); return np.concatenate(R) / 3**.5, c / np.linalg.norm(c)
    C = {n: ciri(x) for n, x in F.items()}; print('kemiripan irama (1 = sama persis):'); K = list(C)
    for a in K: print(f'{a:11}', ' '.join('%5.2f' % (C[a][0] @ C[b][0]) for b in K))
