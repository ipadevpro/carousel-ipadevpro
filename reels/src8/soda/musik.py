"""Musik + efek (CC0, template/sfx) episode soda."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../template/reel8bit'))
from musik8 import *
from sfx import efek
for t in (4.8, 9.9, 12.3, 16.05, 17.93, 19.8, 21.68, 24.0): efek('wus2', t - .08, .32)
for i in range(7): efek('air', .1 + i * .26, .5, 1.6, potong=.22); efek('wus', .1 + i * .26, .2, 1.3)
efek('gelembung_loop', 2.0, .3, potong=2.7); efek('salah', 2.6, .3, 1.2)
efek('pop2', 4.8, 1.0); efek('ledak', 4.82, .6, 1.4); efek('desis', 4.9, .7, .8, ulang=4, jeda=.75); efek('air', 5.0, .4, 1.3, potong=4.4); [efek('ciprat', 7.4 + i * .5, .5) for i in range(4)]
[efek('pop', 9.9 + i * .08, .6, .8 + .05 * i) for i in range(9)]
[efek(('gelembung', 'gelembung2')[i % 2], 12.4 + i * .24, .4, .9 + .06 * (i % 5)) for i in range(14)]
efek('desis', 16.05, .6, 1, ulang=2, jeda=.8); efek('salah', 16.95, .35)
[efek('hitung', 17.95 + i * .23, .22, 1.6) for i in range(8)]
[efek('desis', 19.9 + i * .63, .35, 1.7, potong=.3) for i in range(7)]
efek('benar', 19.85, .3); efek('benar', 21.75, .3, 1.12); efek('popper', 25.45, .4); [ting(25.42 + i * .09, m, .12) for i, m in enumerate((81, 84, 88, 93))]
selesai(__file__, 'terang', 1)
