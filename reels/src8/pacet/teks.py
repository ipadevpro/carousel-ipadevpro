"""Teks layar episode pacet."""
from komposit import *
SHOT = [(4.8, (.3, 2, 3.8)), (9.9, (5.6, 7.5, 9.3)), (12.3, (10.5, 11.9)), (16.05, (13, 14.8)), (17.93, (16.6, 17.4)), (19.8, (18.4, 19.2)), (21.68, (20.1, 21)), (24., (22, 22.6, 23.6)), (99, (24.5, 26, 27.5))]
GUNCANG = [(12.3, 12.7)]
def hud(im, t):
    cap(im, t, 0, 4.75, 'PACET NEMPEL', 'DI KAKI?')
    if 2.55 < t < 4.8: cross(im, 108, 106, 15, ease(t, 2.55, 2.95)); chip(im, t, 2.75, 4.8, 'JANGAN DITARIK!', 178, RED)
    cap(im, t, 4.8, 9.9, 'DITARIK PAKSA', 'LUKA BISA ROBEK', RED); cap(im, t, 9.9, 12.25, 'AKU HIRUDIN', 'ZAT PENGENCER', PINK)
    cap(im, t, 12.3, 16.05, 'KUTAHAN DARAH', 'SULIT MEMBEKU', PINK); chip(im, t, 13.6, 16.05, 'WALAU PACET', 176, CYAN); chip(im, t, 14.2, 16.05, 'SUDAH PERGI', 193, CYAN)
    cap(im, t, 16.05, 17.93, 'JANGAN DITABURI', 'GARAM', RED); cap(im, t, 17.93, 19.8, 'JANGAN DISUNDUT', 'API', RED)
    if 16.05 <= t < 19.8: u = t - (16.05 if t < 17.93 else 17.93); cross(im, 67, 125, 24, ease(u, .95, 1.3))
    cap(im, t, 19.8, 21.68, 'SELIPKAN KUKU', 'GESER MULUTNYA', CYAN); cap(im, t, 21.68, 24, 'CUCI, TEKAN', 'LALU PLESTER', CYAN); cap(im, t, 24, 25.42, 'SESAK, BENGKAK?', 'KE PUSKESMAS', RED); cap(im, t, 25.42, 28.1, 'KIRIM KE', 'PEMBINA KEMAH!')
    return im
