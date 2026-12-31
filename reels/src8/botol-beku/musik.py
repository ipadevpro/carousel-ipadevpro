"""Musik + efek (CC0, template/sfx) episode botol-beku."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../template/reel8bit'))
from musik8 import *
from sfx import efek
for t in (4.8, 9.9, 12.3, 16.05, 17.93, 19.8, 21.68, 24.0): efek('wus2', t - .08, .32)
efek('wus', .05, .5, .8); efek('kaca', .6, .25, 1.8, potong=.12); efek('salah', 2.6, .35); efek('angin', .8, .22, 1.2, potong=4)
[efek('hitung', 4.9 + i * .37, .22, .8 + .08 * i) for i in range(9)]; [efek('kretek', 7 + i * .4, .4, 1.4, potong=.3) for i in range(4)]; efek('kaca', 8.4, 1.0); efek('kaca2', 8.45, .7, .8); efek('ledak8', 8.4, .5)
[ting(10.0 + i * .1, 84 + (0, 4, 7, 12)[i % 4], .07) for i in range(14)]; efek('zap2', 11.2, .25, 1.4)
efek('guruh', 12.3, .5, .6); [efek('kretek', 14.3 + i * .35, .5, 1.2, potong=.3) for i in range(5)]
efek('kaca2', 16.95, 1.0); efek('desis', 17.0, .6); efek('cebur', 18.0, .5); efek('air', 18.2, .3, potong=1.5)
efek('mendarat', 20.2, .6); efek('kretek', 22.0, .25, 1.6); efek('alarm', 24.0, .3, .9, ulang=2, jeda=.65)
efek('benar', 19.85, .3); efek('benar', 21.75, .3, 1.12); efek('popper', 25.45, .4); [ting(25.42 + i * .09, m, .12) for i, m in enumerate((81, 84, 88, 93))]
selesai(__file__, 'terang', -3)
