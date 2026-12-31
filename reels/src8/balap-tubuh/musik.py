"""Musik balapan #2: di dalam perut"""
import os, sys; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.join(D, '../../../template/reel8bit')]
from musik8 import *
from gaya import selesai
from sfx import efek
import arena
arena.L.suara(efek, ting)
for i in range(6): efek('ciprat', 9.3 + i * .32, .22, 1 + .1 * (i % 3))
efek('gelembung_loop', 8.6, .22, potong=3.6); efek('air', 12.6, .2, potong=3.2)
for i in range(9): efek('kentut', 22.0 + i * .37, .5 if i % 3 == 0 else .28, 1 + .12 * (i % 4))
efek('peluit', 21.5, .3, 1.2); efek('cebur', 25.1, .6)
selesai(__file__, 'sirkus', 0)
