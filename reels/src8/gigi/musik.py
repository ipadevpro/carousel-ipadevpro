"""Efek suara episode gigi; musiknya dari mesin."""
import os, sys; sys.path.insert(0, os.environ.get('MESIN') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../template/reel8bit'))
from musik8 import *
add(fx, 0, tone(1200, .5, .12, tri=True, fr2=300))      # gigi jatuh
for t, v in ((.5, .4), (1.0, .25), (1.3, .15)): add(fx, t, noise(.06, v, 3)); add(fx, t, tone(1500, .10, v * .5, tri=True, fr2=900))
add(fx, 1.7, tone(300, .7, .10, tri=True, fr2=620, dec=1)); [add(fx, 2.6 + i * .17, tone(196, .13, .20, .5)) for i in range(2)]
for i in range(9): add(fx, 2.45 + i * .24, noise(.16, .10, 1, 1.5))      # digosok
for i in range(6): ting(4.95 + i * .12, 76 + 2 * i, .07)
for i in range(6): add(fx, 6.6 + i * .22, noise(.17, .20, 1, 1.5)); add(fx, 6.7 + i * .22, tone(700 + 90 * i, .06, .09, tri=True, fr2=1100))
for i in range(9): add(fx, 8.0 + i * .13, noise(.10, .20, 1, 3))      # tisu
for i in range(5): add(fx, 8.7 + i * .2, tone(f(70 - 2 * i), .18, .13, .25))      # layu
for i, m in enumerate((72, 79, 84)): add(fx, 9.95 + i * .1, tone(f(m), .12, .14))
for i in range(15): add(fx, 12.45 + i * .234, tone(1900 if i % 2 else 1400, .03, .16, .5)); add(fx, 12.45 + i * .234, noise(.02, .16, 1))      # jam berdetak
ting(16.6, 84, .14); ting(17.3, 88, .12)
add(fx, 18.35, noise(1.35, .16, 1, .8)); [add(fx, 18.4 + i * .1, tone(500 + 50 * (i % 5), .08, .08, tri=True, fr2=900)) for i in range(13)]      # susu mengucur
add(fx, 19.85, tone(1100, .5, .10, tri=True, fr2=420)); add(fx, 20.35, noise(.5, .36, 2, 3)); add(fx, 20.4, tone(260, .22, .24, tri=True, fr2=760))      # cemplung
for i in range(7): add(fx, 21.8 + i * .22, tone(240, .08, .16, tri=True, fr2=130))
ting(23.4, 81, .14); ting(23.52, 88, .14); [add(fx, 24.0 + i * .18, tone(196, .13, .16, .5)) for i in range(2)]; [ting(25.42 + i * .09, m, .13) for i, m in enumerate((77, 81, 84, 89))]
selesai(__file__, 'terang', 3)
