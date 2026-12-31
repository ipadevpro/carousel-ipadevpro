"""Musik + efek balapan #1. Detik keluar mengikuti KELUAR di arena.py."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../template/reel8bit'))
from musik8 import *
from gaya import selesai
from sfx import efek
for i in range(12): efek('lompat2', .15 + i * .2, .16, 1 + i * .05); ting(.15 + i * .2, 72 + (0, 2, 4, 5, 7, 9, 11, 12, 14, 16, 17, 19)[i], .05)
for t in (3.0, 3.6, 4.2): efek('hitung', t, .5)
efek('mulai', 4.8, .6); efek('wus', 4.85, .4)
for t in (8.45, 12.3, 16.05, 19.8): efek('wus2', t - .1, .4)
for t in (6.45, 6.72, 7.78): efek('lendir', t + .2, .55); efek('gelembung', t + .7, .4, ulang=3, jeda=.2)
for i in range(6): efek('ciprat', 6.0 + i * .36, .18, 1.2)
for t in (9.75, 9.98, 10.68): efek('wus_balik', t - .05, .4); efek('klang' if t > 10 else 'klang2', t + .3, .55)
efek('hujan', 11.4, .3, potong=4.9); efek('petir', 14.175, 1.0); efek('ledak', 14.175, .5); efek('petir2', 15.11, .9); efek('listrik', 15.12, .5, ulang=2, jeda=.3); efek('kretek', 14.4, .3); efek('nyala', 13.4, .35); efek('mesin', 14.5, .4)
for i in range(6): efek('pegas', 16.1 + i * .58, .28, .8)
efek('jatuh', 17.72, .5); efek('berat', 18.6, .5)
for i in range(7): efek('seluncur', 19.9 + i * .24, .22, 1.3)
efek('peluit_turun', 21.5, .4); efek('mendarat', 22.0, .6); efek('embus', 22.1, .35, 1.3, ulang=3, jeda=1.1)
efek('menang', 25.42, .55); efek('sorak', 25.5, .35); efek('popper', 25.45, .5)
selesai(__file__, 'koplo', 0)
