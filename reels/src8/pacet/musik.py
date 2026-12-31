"""Musik + efek (CC0, template/sfx) episode pacet."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../template/reel8bit'))
from musik8 import *
from sfx import efek
for t in (4.8, 9.9, 12.3, 16.05, 17.93, 19.8, 21.68, 24.0): efek('wus2', t - .08, .32)
[efek('blob', .1 + i * .25, .5, .9 + .1 * i) for i in range(4)]; efek('remuk', .9, .6); efek('wus', 1.5, .4); efek('salah', 2.6, .35); [efek('pegas', 2.4 + i * .7, .35, .7) for i in range(3)]
[efek('pegas', 5.0 + i * .7, .4, .6 + .06 * i) for i in range(7)]; efek('lendir', 7.5, .4, .7)
[efek('lompat2', 9.95 + i * .94, .25) for i in range(3)]; [efek('gelembung', 12.4 + i * .3, .35, .8 + .05 * (i % 4)) for i in range(12)]
[efek('hujan', 16.2 + i * .5, .35, 1.8, potong=.4) for i in range(3)]; efek('salah', 16.95, .3); efek('api', 18.35, .7); efek('kretek', 18.5, .4); efek('salah', 18.9, .3)
efek('wus2', 20.2, .5); efek('peluit_turun', 20.7, .4, 1.1); efek('blob', 21.3, .7); efek('mendarat', 22.2, .5); efek('pop2', 23.4, .6)
efek('benar', 19.85, .3); efek('benar', 21.75, .3, 1.12); efek('popper', 25.45, .4); [ting(25.42 + i * .09, m, .12) for i, m in enumerate((81, 84, 88, 93))]
selesai(__file__, 'terang', 2)
