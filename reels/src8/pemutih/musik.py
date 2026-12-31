"""Musik + efek (CC0, template/sfx) episode pemutih."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../template/reel8bit'))
from musik8 import *
from sfx import efek
for t in (4.8, 9.9, 12.3, 16.05, 17.93, 19.8, 21.68, 24.0): efek('wus2', t - .08, .32)
efek('air', 0, .5, 1.1, potong=4.6); efek('gelembung_loop', 1.2, .4, potong=3.4); efek('salah', 2.6, .35); efek('alarm', 4.8, .45, ulang=3, jeda=.7); efek('desis', 4.8, .5, .6, ulang=3, jeda=1)
[efek('gelembung', 7.4 + i * .4, .4, .7) for i in range(5)]; efek('wus_balik', 10.6, .5); efek('ledak8', 11.0, .7); efek('gelombang', 11.0, .4)
[efek('pop', 12.4 + i * .1, .4, .7 + .02 * i) for i in range(34)]; efek('guruh', 12.3, .5, .7)
for t in (16.05, 17.93): efek('lendir', t + .2, .4, .8); efek('salah', t + .85, .35, 1.1)
[efek('mendarat', 19.85 + i * .16, .35) for i in range(11)]; efek('embus', 21.7, .5, 1.1); efek('embus', 22.9, .4, 1.3)
[efek('alarm', 24.0 + i * .46, .45, (1.2, .95)[i % 2], potong=.4) for i in range(3)]
efek('benar', 19.85, .3); efek('benar', 21.75, .3, 1.12); efek('popper', 25.45, .4); [ting(25.42 + i * .09, m, .12) for i, m in enumerate((81, 84, 88, 93))]
selesai(__file__, 'gelap', 0)
