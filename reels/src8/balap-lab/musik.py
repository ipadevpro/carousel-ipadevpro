"""Musik + efek balapan #1. Detik keluar mengikuti KELUAR di arena.py."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../template/reel8bit'))
from musik8 import *
for i in range(12): ting(.1 + i * .14, 72 + (0, 2, 4, 7, 9, 12)[i % 6] + 12 * (i // 6), .07)      # perkenalan 12 pelari
for t, m in ((3.0, 69), (3.6, 69), (4.2, 69)): add(fx, t, tone(f(m), .22, .24, .5, dec=3))
add(fx, 4.8, tone(f(81), .7, .28, .5, dec=2.5))
for t in (6.45, 6.72, 7.78): add(fx, t + .35, tone(420, .7, .20, tri=True, fr2=90, dec=2)); [add(fx, t + .6 + i * .13, tone(260 + 70 * (i % 3), .07, .12, tri=True, fr2=520)) for i in range(5)]      # amblas
for i in range(8): add(fx, 8.6 + i * .25, tone(110, .22, .10, .3, fr2=125, dec=.5))      # dengung magnet
for t in (9.75, 9.98, 10.68): add(fx, t, tone(240, .28, .14, .25, fr2=900, dec=1)); add(fx, t + .3, tone(1900, .25, .16, .25, dec=6)); add(fx, t + .3, noise(.05, .3, 4))      # klang
add(fx, 11.6, noise(4.3, .07, 1, .3))      # hujan
for t, v in ((14.175, .8), (15.11, .65)): add(fx, t, noise(.12, v, 1, 2)); add(fx, t, noise(1.3, v * .8, 7, 4)); add(fx, t, tone(120, 1.0, .4, tri=True, fr2=32, dec=3))
for i in range(12): add(fx, 14.5 + i * .12, tone(70 + 6 * i, .11, .10, .3, dec=1))      # mesin
for i in range(6): add(fx, 16.1 + i * .58, tone(260, .45, .13, tri=True, fr2=820, dec=1.5))      # lompat di Bulan
add(fx, 17.72, tone(900, 1.1, .18, tri=True, fr2=110, dec=1))      # jatuh ke kawah
for i in range(9): add(fx, 19.9 + i * .18, noise(.05, .12, 2, 3))      # kaki selip
add(fx, 21.5, tone(500, .45, .18, fr2=1100, dec=1)); add(fx, 22.0, noise(.12, .4, 5)); add(fx, 22.1, noise(2.4, .10, 1, .6)); add(fx, 22.1, tone(300, 2.3, .08, tri=True, fr2=900, dec=.3))      # terpeleset, meluncur
for i, m in enumerate((81, 84, 88, 93, 96)): ting(25.42 + i * .08, m, .15)
selesai(__file__, 'terang', -2)
