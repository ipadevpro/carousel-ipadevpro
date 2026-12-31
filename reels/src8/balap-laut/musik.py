"""Musik balapan #4: laut dalam"""
import os, sys; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.join(D, '../../../template/reel8bit')]
from musik8 import *
from gaya import selesai
from sfx import efek
import arena
arena.L.suara(efek, ting)
efek('cebur', 4.8, .6); efek('gelembung_loop', 5.0, .28, potong=3.4); efek('guruh', 12.4, .4, .6); efek('guruh', 16.1, .35, .5)
for i in range(10): efek(('gelembung', 'gelembung2')[i % 2], 9 + i * 1.3, .3, 1 + .1 * (i % 3))
efek('gelembung_loop', 21.9, .5, .8, potong=3.4); efek('peluit', 21.5, .3, 1.1)
selesai(__file__, 'laut', 0)
