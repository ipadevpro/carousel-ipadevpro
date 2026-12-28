"""Render 3D -> pixel art 180x225 (1 piksel = 6x6) + layar dialog ala game -> 1080x1350.
python3 kompos.py <folder src episode>; isi dari teks.py: S, JANGAN, tempel(im, n, titik)"""
import sys, json, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../reel8bit'))
import komposit as K; from komposit import *
D = os.path.dirname(os.path.abspath(__file__)); GW, GH = 180, 225; J = ImageFont.truetype(D + '/font/jersey10.ttf', 19); GRN = hx('8df09a'); BG = (18, 10, 34)
# ukuran Jersey 10 yang pas satu piksel = satu kisi
upm = 1400; J = ImageFont.truetype(D + '/font/jersey10.ttf', upm / 75)
TX = []; U = 5       # teks isi digambar sesudah gambar diperbesar: 1 piksel huruf = 5x5
def tulis(im):
    while TX:
        x, y, s, c, tepi = TX.pop(0); w = int(J.getlength(s.replace('*', ''))) + 6; m1 = Image.new('1', (w, 22)); m2 = Image.new('1', (w, 22)); px = 2
        for i, seg in enumerate(s.split('*')): ImageDraw.Draw(m2 if i % 2 else m1).text((round(px), 1), seg, font=J, fill=1); px += J.getlength(seg)
        a1, a2 = np.array(m1), np.array(m2); o = a1 | a2
        if tepi: o = np.logical_or.reduce([np.roll(o, (p, q), (0, 1)) for p in (-1, 0, 1) for q in (-1, 0, 1)])
        for a, k in (((o, BG),) if tepi else ()) + ((a1, c), (a2, HL)): im.paste(k, (x - 2 * U, y - U), Image.fromarray(a.repeat(U, 0).repeat(U, 1)))
HL = YEL
def judul(im, a, b, c, y=22):
    A = np.array(im); A[y:y + 32] = BG; A[y + 31] = c; A[y] = c; im.paste(Image.fromarray(A)); text(im, a, GW / 2, y + 6); text(im, b, GW / 2, y + 19, c)
def kotak(im, y0, y1, c):
    d = ImageDraw.Draw(im); x0, x1 = 7, GW - 8
    d.rectangle((x0 + 2, y0, x1 - 2, y1), fill=BG); d.rectangle((x0, y0 + 2, x1, y1 - 2), fill=BG); d.rectangle((x0 + 1, y0 + 1, x1 - 1, y1 - 1), fill=BG)
    d.line((x0 + 4, y0 + 2, x1 - 4, y0 + 2), fill=c); d.line((x0 + 4, y1 - 2, x1 - 4, y1 - 2), fill=c); d.line((x0 + 2, y0 + 4, x0 + 2, y1 - 4), fill=c); d.line((x1 - 2, y0 + 4, x1 - 2, y1 - 4), fill=c)
    for x, y in ((x0 + 3, y0 + 3), (x1 - 3, y0 + 3), (x0 + 3, y1 - 3), (x1 - 3, y1 - 3)): d.point((x, y), fill=c)
def dialog(im, baris, c, y1=206):
    y0 = y1 - 11 * len(baris) - 9; kotak(im, y0, y1, c)
    for i, s in enumerate(baris): w = J.getlength(s.replace('*', '')) * U; w <= 925 or sys.exit(f'KEPANJANGAN: {s!r} {w:.0f} dari maks 925'); TX.append((78, y0 * 6 + 18 + i * 66, s, WHITE, False))
def kaki(im, n):
    d = ImageDraw.Draw(im); TX.append((48, 1256, '@ipadevpro', WHITE, True))
    for i in range(6): x = 171 - (6 - i) * 8; d.rectangle((x - 1, 212, x + 5, 218), fill=BG); d.rectangle((x, 213, x + 4, 217), fill=YEL if i < n else (92, 80, 120))
def label(im, s, x, y, c=WHITE):
    w = len(s) * 8; x = int(x - w / 2); ImageDraw.Draw(im).rectangle((x - 3, y - 3, x + w + 1, y + 9), fill=BG, outline=c); sp = tsp(s, c, 1, False); im.paste(sp, (x - 3, y - 3), sp)
def silang(im, titik, s=15): cross(im, int(titik[0]), int(titik[1]), s, 1)
def sampul(im, a, b): kotak(im, 171, 206, RED); text(im, a, GW / 2, 178); text(im, b, GW / 2, 191, RED)
def buat(n):
    r = Image.open(f'{EP}/3d/{n}.png'); im = small(grade(r).resize((GW * 3, GH * 3), Image.BICUBIC), GW, GH); im = debu(pixelize(im, mkpal([im], 32)), n * 3.7, 34, 54, 170); a, b, c, bar = T.S[n]
    if hasattr(T, 'tempel'): T.tempel(im, n, json.load(open(f'{EP}/3d/{n}.json')))
    judul(im, a, b, c)
    if n == 1: sampul(im, *T.JANGAN)
    else: dialog(im, bar, c)
    kaki(im, n); b = im.resize((1080, 1350), 0); tulis(b); b.save(f'{EP}/../slide{n}.jpg', quality=95, subsampling=0); return b.resize((540, 675), Image.BOX)
if __name__ == '__main__':
    sys.modules['kompos'] = sys.modules[__name__]; EP = os.path.abspath(sys.argv[1]); sys.path.insert(0, EP); import teks as T
    L = Image.new('RGB', (3 * 550, 2 * 685))
    for n in range(1, 7): L.paste(buat(n), ((n - 1) % 3 * 550, (n - 1) // 3 * 685))
    L.save(EP + '/lembar.png')
