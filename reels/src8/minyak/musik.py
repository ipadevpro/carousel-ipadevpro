"""Efek suara episode minyak; musiknya dari mesin."""
import os, sys; sys.path.insert(0, os.environ.get('MESIN') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../template/reel8bit'))
from musik8 import *
def api(a, b, v):      # api berderak
    t = a
    while t < b: add(fx, t, noise(.05, v * float(R_.uniform(.4, 1)), int(R_.integers(2, 6)), 5)); t += float(R_.uniform(.05, .16))
add(fx, 0, noise(.7, .35, 4, 3)); api(0, 4.7, .20); add(fx, 1.7, tone(300, .7, .10, tri=True, fr2=620, dec=1))      # gayung datang
[add(fx, 2.6 + i * .17, tone(196, .13, .20, .5)) for i in range(2)]
for i, d in enumerate((.45, .75, .9, 1.1, 1.3, 1.45)): add(fx, 4.85 + d, tone(900 - i * 60, .14, .20, tri=True, fr2=260))      # tetes masuk
for i in range(12): add(fx, 5.6 + i * .09, tone(420 - 18 * i, .08, .08, tri=True, fr2=700 - 25 * i))      # tenggelam
add(fx, 6.75, noise(1.2, .26, 1, -1.2)); [add(fx, 6.8 + i * .07, tone(300 + 40 * i, .07, .10, tri=True, fr2=600 + 60 * i)) for i in range(15)]      # mendidih
add(fx, 7.95, noise(1.5, .60, 6, 4)); add(fx, 7.95, tone(150, .9, .45, tri=True, fr2=36, dec=3)); api(8.3, 9.9, .26)      # menyembur
for i, m in enumerate((72, 79, 84)): add(fx, 9.95 + i * .1, tone(f(m), .12, .14))
add(fx, 12.3, noise(1.1, .40, 3, 4)); [add(fx, 12.4 + i * .3, noise(.26, .10, 1, 1.5)) for i in range(11)]
for i in range(6): add(fx, 16.1 + i * .33, noise(.24, .22, 2, 2))      # dikibas
for i in range(9): add(fx, 17.95 + i * .2, tone(130 if i % 2 else 165, .09, .20, tri=True, fr2=70)); add(fx, 18.0 + i * .2, noise(.12, .12, 3, 2))      # lari
api(19.8, 20.7, .10); [ting(20.3 + i * .08, 80 + i, .08) for i in range(7)]; add(fx, 20.95, noise(.04, .4, 5)); add(fx, 20.98, tone(500, .5, .08, tri=True, fr2=120))      # kenop
api(21.7, 22.6, .18); add(fx, 22.72, tone(f(74), .9, .22, .5, dec=4)); add(fx, 22.72, tone(f(81) * 1.02, .7, .13, .25, dec=5)); add(fx, 22.75, noise(.8, .16, 1, 3))      # tutup logam
[add(fx, 24.0 + i * .35, tone(f(81 if i % 2 else 76), .30, .13, .5, dec=1)) for i in range(4)]; [ting(25.42 + i * .09, m, .13) for i, m in enumerate((77, 81, 84, 89))]
selesai(__file__, 'gelap', 2)
