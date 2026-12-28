"""Efek suara episode raksa; musiknya dari mesin."""
import os, sys; sys.path.insert(0, os.environ.get('MESIN') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../template/reel8bit'))
from musik8 import *
add(fx, 0, tone(1500, .5, .10, fr2=280, dec=.3))                       # jatuh
add(fx, .5, noise(.35, .5, 5)); [ting(.5 + i * .045, int(R_.integers(96, 110)), .13) for i in range(9)]   # pecah
for i in range(14): ting(.8 + i * .09 + i * i * .004, int(R_.integers(86, 100)), .07)
for k in range(5): add(fx, 2.5 + k * .4, noise(.18, .10, 3))
for t in (5.6, 6.75, 7.4): add(fx, t, noise(.40, .30, 3, 2))             # sapu
for t0 in (5.8, 7.52): [ting(t0 + i * .05, int(R_.integers(88, 106)), .08) for i in range(16)]
for i, m in enumerate((74, 77, 81)): add(fx, 9.95 + i * .1, tone(f(m), .12, .14))
for i in range(10): add(fx, 12.35 + i * .33, tone(300 + 30 * i, .28, .06, tri=True, fr2=900))   # uap
add(fx, 16.05, noise(1.75, .13, 3, .5)); add(fx, 16.05, tone(170, 1.75, .08, fr2=260, dec=.2))   # vacuum
for i in range(16): add(fx, 17.98 + i * .1, tone(520 - i * 18, .08, .11, tri=True, fr2=900 - i * 25))   # wastafel
add(fx, 19.85, noise(.6, .22, 2, 3)); [ting(20.3 + i * .12, m, .10) for i, m in enumerate((86, 89, 93, 98))]
for i in range(8): add(fx, 21.8 + i * .2, noise(.10, .13, 3, 2)); ting(21.85 + i * .2, 90 + i, .05)
for i in range(8): add(fx, 24.05 + i * .14, noise(.05, .22, 6, 2))
add(fx, 25.2, tone(180, .15, .3, tri=True, fr2=70)); [ting(25.42 + i * .09, m, .13) for i, m in enumerate((81, 84, 88, 93))]
selesai(__file__, 'terang', 0)
