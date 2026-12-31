"""Musik + efek (CC0, template/sfx) episode lipan."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../template/reel8bit'))
from musik8 import *
from sfx import efek
for t in (4.8, 9.9, 12.3, 16.05, 17.93, 19.8, 21.68, 24.0): efek('wus2', t - .08, .32)
[efek('mendarat', .02 + i * .07, .22, 1.8) for i in range(36)]; efek('remuk', .5, .8); efek('wus', 1.7, .5); efek('klang', 2.3, .3, 1.8, potong=.3); efek('salah', 2.6, .35)
efek('wus_balik', 4.85, .5); efek('remuk', 5.3, .9, .7); [efek('gelembung', 5.4 + i * .2, .35, .7 + .04 * i) for i in range(12)]; efek('klang', 7.8, .35, 1.5, potong=.4)
[efek('lompat2', 9.95 + i * .94, .25) for i in range(3)]; efek('gelombang', 12.3, .5); efek('salah', 12.5, .3); [efek('blob', 12.8 + i * .45, .3, .8) for i in range(7)]
[efek('pegas', 16.1 + i * .4, .3, .5) for i in range(4)]; efek('salah', 16.95, .3); efek('gelembung_loop', 17.95, .4, .8, potong=1.7); efek('salah', 18.9, .3)
efek('air', 19.9, .6, potong=1.75); [efek('gelembung2', 20.3 + i * .18, .3, 1.3) for i in range(7)]; efek('mendarat', 22.5, .6); efek('kaca', 22.5, .2, 1.8, potong=.1); efek('alarm', 24.0, .3, ulang=2, jeda=.65)
efek('benar', 19.85, .3); efek('benar', 21.75, .3, 1.12); efek('popper', 25.45, .4); [ting(25.42 + i * .09, m, .12) for i, m in enumerate((81, 84, 88, 93))]
selesai(__file__, 'gelap', -2)
