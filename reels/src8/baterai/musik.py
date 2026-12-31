"""Musik + efek (CC0, template/sfx) episode baterai."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../template/reel8bit'))
from musik8 import *
from sfx import efek
for t in (4.8, 9.9, 12.3, 16.05, 17.93, 19.8, 21.68, 24.0): efek('wus2', t - .08, .32)
[efek('hitung', .1 + i * .3, .3, 1.5) for i in range(5)]; efek('wus', 1.55, .5); efek('salah', 2.6, .4)
efek('zap', 4.8, .8); efek('ledak', 4.82, .9); efek('api', 4.9, .6); efek('kretek', 5.4, .6, ulang=4, jeda=1.0); efek('alarm', 7.4, .35, ulang=3, jeda=.7)
[efek('gelembung', 9.95 + i * .2, .35, 1.1) for i in range(10)]; efek('berat', 12.35, .9); efek('listrik', 12.72, .7, ulang=7, jeda=.42); efek('api', 13.8, .5, .8); efek('kretek', 14.4, .6, ulang=2, jeda=.8)
efek('zap2', 16.1, .3); efek('salah', 16.95, .35); efek('peluit_turun', 17.95, .3); efek('klang2', 18.75, .4, .8); efek('salah', 18.9, .3)
efek('pop2', 20.6, .6); efek('wus', 20.9, .4); [efek('mendarat', 21.75 + i * .21, .3) for i in range(9)]; efek('desis', 24.0, .7, .9); efek('alarm', 24.2, .45, ulang=2, jeda=.6)
efek('benar', 19.85, .3); efek('benar', 21.75, .3, 1.12); efek('popper', 25.45, .4); [ting(25.42 + i * .09, m, .12) for i, m in enumerate((81, 84, 88, 93))]
selesai(__file__, 'gelap', -3)
