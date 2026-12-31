"""Teks layar episode lipan."""
from komposit import *
SHOT = [(4.8, (.3, 2, 3.8)), (9.9, (5.1, 6.5, 8.8)), (12.3, (10.5, 11.9)), (16.05, (13, 14.8)), (17.93, (16.6, 17.4)), (19.8, (18.4, 19.2)), (21.68, (20.6, 21.3)), (24., (22, 23)), (99, (24.5, 26, 27.5))]
GUNCANG = [(5.3, 5.6), (12.3, 12.7)]
def hud(im, t):
    cap(im, t, 0, 4.75, 'TANGAN DIGIGIT', 'LIPAN?')
    if 2.55 < t < 4.8: cross(im, 86, 92, 17, ease(t, 2.55, 2.95)); chip(im, t, 2.75, 4.8, 'JANGAN DISAYAT!', 178, RED)
    cap(im, t, 4.8, 7.3, 'BISANYA SUDAH', 'MENYEBAR', PINK); cap(im, t, 7.3, 9.9, 'DISAYAT PUN', 'TAK TERKEJAR', RED); cap(im, t, 9.9, 12.25, 'AKU BISA LIPAN', 'SI API TARING', PINK)
    cap(im, t, 12.3, 16.05, 'SAYATAN CUMA', 'JADI LUKA BARU', RED); chip(im, t, 13.8, 16.05, 'RAWAN INFEKSI', 200, CYAN)
    cap(im, t, 16.05, 17.93, 'JANGAN DIIKAT', 'ATAU DIISAP', RED); cap(im, t, 17.93, 19.8, 'JANGAN BENSIN', 'MINYAK TANAH', RED)
    if 16.05 <= t < 19.8: u = t - (16.05 if t < 17.93 else 17.93); cross(im, 67, 125, 24, ease(u, .95, 1.3))
    cap(im, t, 19.8, 21.68, 'CUCI SABUN', 'AIR MENGALIR', CYAN); cap(im, t, 21.68, 24, 'KOMPRES DINGIN', 'DAN TINGGIKAN', CYAN); cap(im, t, 24, 25.42, 'SESAK, BENGKAK', 'MELUAS? BEROBAT', RED); cap(im, t, 25.42, 28.1, 'KIRIM KE', 'WALI KELASNYA!')
    return im
