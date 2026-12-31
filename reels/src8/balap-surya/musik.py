"""Musik balapan #3: tata surya"""
import os, sys; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.join(D, '../../../template/reel8bit')]
from musik8 import *
from gaya import selesai
from sfx import efek
import arena
arena.L.suara(efek, ting)
efek('kretek', 5.0, .3, ulang=3, jeda=1); efek('embus', 8.7, .25, .7, ulang=2, jeda=1.6)
for i in range(7): efek('pegas', 9.0 + i * .45, .16, 1 + .1 * (i % 4))
efek('angin', 16.2, .25, 1.3, potong=3.4); efek('angin', 19.9, .5, 1.1, potong=5.4); efek('peluit', 21.5, .35, 1.1); efek('embus', 22.0, .5, 1.3, ulang=3, jeda=1.1)
selesai(__file__, 'synthwave', 5)
