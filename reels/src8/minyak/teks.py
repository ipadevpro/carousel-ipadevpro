"""Teks dan efek layar episode minyak."""
from komposit import *
ORA = (255, 150, 60)
SHOT = [(4.8, (.7, 2.2, 3.8)), (7.95, (5.2, 6.4, 7.5)), (9.9, (8.1, 8.6, 9.5)), (12.3, (10.5, 11.9)), (16.05, (12.6, 13.4, 15)), (17.93, (16.5, 17.3)), (19.8, (18.3, 19.2)), (21.68, (20, 21.3)), (24., (22, 22.4, 23.4)), (99, (24.5, 26, 27.5))]
GUNCANG = [(7.95, 8.7), (12.3, 12.7)]
def hud(im, t):
    cap(im, t, 0, 4.75, 'MINYAK GORENG', 'TERBAKAR?', ORA)
    if 2.55 < t < 4.8: cross(im, 97, 92, 20, ease(t, 2.55, 2.95)); chip(im, t, 2.75, 4.8, 'JANGAN SIRAM AIR', 172, RED)
    cap(im, t, 4.8, 6.65, 'AIR TENGGELAM', 'KE DASAR WAJAN', CYAN); cap(im, t, 6.65, 7.95, 'LALU JADI UAP', 'DALAM SEKEJAP', CYAN); cap(im, t, 7.95, 9.9, 'API MENYEMBUR', 'KE MANA-MANA', RED)
    cap(im, t, 9.9, 12.25, 'AKU SETETES AIR', 'PELEDAK WAJAN', CYAN)
    cap(im, t, 12.3, 16.05, 'UAPKU MEMBESAR', 'SEKITAR 1600x', PINK); chip(im, t, 13.4, 16.05, 'MINYAK MENYALA', 182, ORA); chip(im, t, 14.3, 16.05, 'IKUT TERSEMBUR', 201, ORA)
    cap(im, t, 16.05, 17.93, 'JANGAN DIKIBAS', 'PAKAI LAP', RED); cap(im, t, 17.93, 19.8, 'JANGAN DIANGKAT', 'DIBAWA LARI', RED)
    if 16.05 <= t < 19.8: u = t - (16.05 if t < 17.93 else 17.93); cross(im, 67, 118, 24, ease(u, .95, 1.3))
    cap(im, t, 19.8, 21.68, 'MATIKAN KOMPOR', 'BILA AMAN', CYAN); cap(im, t, 21.68, 24, 'TUTUP WAJANNYA', 'PAKAI LOGAM', CYAN); chip(im, t, 22.9, 24, 'BIARKAN DINGIN', 184, CYAN)
    cap(im, t, 24, 25.42, 'API MENJALAR?', 'KELUAR, KE 113', RED); cap(im, t, 25.42, 28.1, 'KIRIM KE', 'GRUP KELUARGA!')
    return im
