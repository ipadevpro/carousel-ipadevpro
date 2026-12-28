"""Teks dan efek layar episode raksa."""
from komposit import *
# (akhir adegan, detik contoh untuk palet)
SHOT = [(4.8, (.7, 2, 3.6)), (9.9, (5.2, 6.3, 7.6, 9.5)), (12.3, (10.5, 11.9)), (16.05, (13, 14.5)), (17.93, (16.5, 17.3)), (19.8, (18.1, 18.8)), (21.68, (20, 21)), (24., (22, 23)), (99, (24.5, 26, 27.5))]
GUNCANG = [(.5, .8)]      # layar bergetar saat pecah
def efek(im, t):
    if 7.9 < t < 9.9: im = vapor(im, t, [(90, 300), (170, 330), (230, 300), (120, 420)], .55 * ease(t, 8.3, 9.2), 3, 170, 16)
    if 12.3 <= t < 16.05: im = vapor(im, t, [(180, 330), (120, 360), (240, 360), (30, 420), (330, 420)], ease(t, 12.25, 12.6), 0, 300, 34, 95)
    if 16.2 < t < 17.93: im = vapor(im, t, [(330, 170), (300, 230)], ease(t, 16.3, 16.8), 9, 170, 20, 110, -90)
    if 20.1 < t < 21.68: im = vapor(im, t, [(110, 530), (180, 520), (250, 540)], .75 * (1 - ease(t, 20.9, 21.6)), 5, 330, 20, 26)
    return im
def tempel(im, t):
    if t >= 24: d = ImageDraw.Draw(im); d.rectangle((33, 106, 101, 127), fill=OUT); d.rectangle((34, 107, 100, 126), fill=YEL); sp = tsp('RAKSA B3', OUT, 1, False); im.paste(sp, (33, 111), sp)
def hud(im, t):
    cap(im, t, 0, 4.75, 'TERMOMETER', 'RAKSA PECAH?')
    if 2.55 < t < 4.8: cross(im, 106, 101, 17, ease(t, 2.55, 2.95)); chip(im, t, 2.75, 4.8, 'JANGAN DISAPU!', 158, RED)
    cap(im, t, 4.8, 7.95, 'SAPU BIKIN', 'MAKIN PECAH'); cap(im, t, 7.95, 9.9, 'NYELIP KE', 'CELAH UBIN'); cap(im, t, 9.9, 12.25, 'AKU RAKSA', 'SI PERAK CAIR', CYAN)
    cap(im, t, 12.3, 16.05, 'BAHAYANYA', 'ADA DI UAPKU', PINK); chip(im, t, 13.4, 16.05, 'TAK TERLIHAT', 176, CYAN); chip(im, t, 14.3, 16.05, 'TAK BERBAU', 195, CYAN)
    cap(im, t, 16.05, 17.93, 'JANGAN', 'DI-VACUUM', RED); cap(im, t, 17.93, 19.8, 'JANGAN KE', 'WASTAFEL', RED)
    if 16.05 <= t < 19.8: u = t - (16.05 if t < 17.93 else 17.93); cross(im, 67, 128, 24, ease(u, .95, 1.3))
    cap(im, t, 19.8, 21.68, 'ANAK KELUAR,', 'BUKA JENDELA', CYAN); cap(im, t, 21.68, 24, 'SARUNG TANGAN', '+ KARTON', CYAN); cap(im, t, 24, 25.42, 'TOPLES RAPAT', '= LIMBAH B3', CYAN); cap(im, t, 25.42, 28.1, 'KIRIM KE', 'GURU IPA!')
    return im
