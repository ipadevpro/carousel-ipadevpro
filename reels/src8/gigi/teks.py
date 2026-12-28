"""Teks dan efek layar episode gigi."""
from komposit import *
SHOT = [(4.8, (.9, 2.2, 3.8)), (7.95, (5.2, 6.6, 7.5)), (9.9, (8.2, 8.9, 9.6)), (12.3, (10.5, 11.9)), (16.05, (12.6, 13.4, 15)), (17.93, (16.5, 17.3)), (19.8, (18.3, 19.2)), (21.68, (20, 21.3)), (24., (22, 22.8, 23.7)), (99, (24.5, 26, 27.5))]
GUNCANG = [(.5, .75), (12.3, 12.7)]
def hud(im, t):
    cap(im, t, 0, 4.75, 'GIGI PERMANEN', 'COPOT UTUH?', PINK)
    if 2.55 < t < 4.8: cross(im, 90, 112, 20, ease(t, 2.55, 2.95)); chip(im, t, 2.75, 4.8, 'JANGAN DISABUN', 182, RED)
    cap(im, t, 4.8, 6.4, 'DI AKARNYA ADA', 'SEL HIDUP', CYAN); cap(im, t, 6.4, 7.95, 'SABUN MENGIKIS', 'SEL-SEL ITU', RED); cap(im, t, 7.95, 9.9, 'TISU KERING', 'BIKIN SEL MATI', RED)
    cap(im, t, 9.9, 12.25, 'AKU SI BENANG', 'PENGIKAT AKAR', PINK)
    cap(im, t, 12.3, 16.05, 'TIAP MENIT', 'AKU MENGERING', RED); chip(im, t, 13.6, 16.05, 'JANGAN DITUNDA', 200, RED)
    cap(im, t, 16.05, 17.93, 'PEGANG BAGIAN', 'PUTIHNYA', CYAN); chip(im, t, 16.8, 17.93, 'BUKAN AKARNYA', 200, CYAN)
    cap(im, t, 17.93, 19.8, 'KOTOR? BILAS', 'SUSU SEBENTAR', CYAN); chip(im, t, 18.6, 19.8, 'JANGAN DIGOSOK', 200, RED)
    cap(im, t, 19.8, 21.68, 'SIMPAN GIGINYA', 'DI DALAM SUSU', CYAN)
    cap(im, t, 21.68, 24, 'SEGERA KE', 'DOKTER GIGI', CYAN); chip(im, t, 22.6, 24, 'ATAU IGD', 212, CYAN)
    cap(im, t, 24, 25.42, 'KALAU GIGI SUSU', 'JANGAN DITANAM', RED); cap(im, t, 25.42, 28.1, 'KIRIM KE', 'GURU PIKET!')
    return im
