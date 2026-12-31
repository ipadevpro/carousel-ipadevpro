"""Musik + efek (CC0, template/sfx) episode knalpot."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../template/reel8bit'))
from musik8 import *
from sfx import efek
for t in (4.8, 9.9, 12.3, 16.05, 17.93, 19.8, 21.68, 24.0): efek('wus2', t - .08, .32)
efek('nyala', 0, .7); efek('mesin', 1.2, .6); efek('mesin', 2.0, .4, .9); efek('wus', 1.7, .4); efek('lendir', 2.4, .6, 1.2); efek('salah', 2.65, .35); efek('desis', 3.2, .4)
efek('lendir', 4.9, .6); efek('lendir', 5.6, .5, 1.2); efek('kretek', 6.4, .5, ulang=3, jeda=1); [efek('gelembung', 7.4 + i * .3, .35, .6) for i in range(8)]
[efek('lompat2', 9.95 + i * .94, .25) for i in range(3)]; efek('api', 12.3, .7); efek('kretek', 13.0, .4, ulang=3, jeda=.9)
efek('kaca', 16.1, .25, 1.6, potong=.12); efek('blob', 16.5, .5); efek('salah', 16.95, .3); [efek('kaca2', 17.95 + i * .08, .25, 1.7, potong=.12) for i in range(6)]; efek('salah', 18.9, .3)
efek('air', 19.9, .7, potong=1.75); efek('ciprat', 20.3, .4); efek('embus', 21.9, .4, 1.2); efek('mendarat', 23.0, .4); efek('alarm', 24.0, .3, ulang=2, jeda=.65)
efek('benar', 19.85, .3); efek('benar', 21.75, .3, 1.12); efek('popper', 25.45, .4); [ting(25.42 + i * .09, m, .12) for i, m in enumerate((81, 84, 88, 93))]
selesai(__file__, 'gelap', 1)
