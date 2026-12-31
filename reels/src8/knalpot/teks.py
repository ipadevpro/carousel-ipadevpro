"""Teks layar episode knalpot."""
from komposit import *
SHOT = [(4.8, (.5, 2.2, 3.8)), (9.9, (5.2, 6.6, 8.8)), (12.3, (10.5, 11.9)), (16.05, (13, 14.8)), (17.93, (16.6, 17.4)), (19.8, (18.4, 19.2)), (21.68, (20.4, 21.3)), (24., (22, 22.6, 23.6)), (99, (24.5, 26, 27.5))]
GUNCANG = [(0, .4), (12.3, 12.7)]
def tempel(im, t):      # palet adegan 1 menjadikan luka cokelat; kembalikan merahnya
    if not .7 < t < 4.2: return
    a = np.array(small2(raw(t)).convert('RGB')).astype(int); m = (a[..., 0] > 130) & (a[..., 1] < a[..., 0] * .52) & (a[..., 2] < a[..., 0] * .52); m[:129] = m[168:] = False; m[:, :70] = m[:, 96:] = False
    b = np.array(im); b[m] = (196, 34, 48); b[m & (a[..., 0] > 215)] = (240, 70, 66); im.paste(Image.fromarray(b))
def hud(im, t):
    cap(im, t, 0, 4.75, 'BETIS KENA', 'KNALPOT PANAS?')
    if 3.4 < t < 4.8: cross(im, 77, 146, 21, ease(t, 3.4, 3.8))
    if 2.55 < t < 4.8: chip(im, t, 2.75, 4.8, 'JANGAN ODOL!', 178, RED)
    cap(im, t, 4.8, 9.9, 'ODOL MENUTUP', 'SEPERTI SELIMUT', RED); chip(im, t, 7.2, 9.9, 'PANAS TERJEBAK', 178, (255, 150, 60)); cap(im, t, 9.9, 12.25, 'AKU EPIDERMIS', 'KULIT TERLUAR', PINK)
    cap(im, t, 12.3, 16.05, 'TERASA DINGIN', 'PADAHAL BELUM', (255, 150, 60)); chip(im, t, 13.8, 16.05, 'MASIH PANAS', 200, RED)
    cap(im, t, 16.05, 17.93, 'JANGAN KECAP', 'ATAU MENTEGA', RED); cap(im, t, 17.93, 19.8, 'JANGAN PAKAI', 'ES BATU', RED)
    if 16.05 <= t < 19.8: u = t - (16.05 if t < 17.93 else 17.93); cross(im, 67, 125, 24, ease(u, .95, 1.3))
    cap(im, t, 19.8, 21.68, 'ALIRI AIR BIASA', 'SEKITAR 20 MNT', CYAN); cap(im, t, 21.68, 24, 'TUTUP LONGGAR', 'KAIN BERSIH', CYAN); cap(im, t, 24, 25.42, 'LEPUH LEBAR?', 'KE PUSKESMAS', RED); cap(im, t, 25.42, 28.1, 'KIRIM KE', 'SATPAM SEKOLAH!')
    return im
