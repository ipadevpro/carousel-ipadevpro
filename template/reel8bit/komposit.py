"""Frame 3D -> pixel art 1080x1920 (kisi 135x240) + teks piksel + musik.
python3 komposit.py <folder episode> cek keluar.png t1 t2 ...   |   python3 komposit.py <folder episode> video
Isi episode ada di <folder>/teks.py: SHOT, hud(im, t), dan bila perlu efek(im, t), tempel(im, t), GUNCANG."""
import importlib.util, math, os, random, subprocess, sys
from functools import lru_cache
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); W, H, FPS, DUR = 360, 640, 30, 28; EP = None; M = None
FONT = ImageFont.truetype(os.path.join(HERE, 'font/ps2p.ttf'), 8)
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16.0
def hx(s): return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))
OUT = (24, 12, 32); WHITE, YEL, CYAN, PINK, RED = hx('fff8e8'), hx('ffd75e'), hx('8df0dc'), hx('ff8f86'), (255, 84, 84); W8 = np.array([.55, .77, .33])
def ease(t, a, b): x = min(1, max(0, (t - a) / (b - a))); return x * x * (3 - 2 * x)
def lerp(a, b, x): return a + (b - a) * x
@lru_cache(4000)
def tsp(s, col, sc=1, outline=True):
    w = int(FONT.getlength(s)) + 2
    m = Image.new('1', (w, 10)); ImageDraw.Draw(m).text((1, 1), s, font=FONT, fill=1)
    a = np.array(m).repeat(sc, 0).repeat(sc, 1)
    a = np.pad(a, 2)
    o = np.zeros_like(a)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1): o |= np.roll(a, (dy, dx), (0, 1))
    if sc > 1: o |= np.roll(o, 2, 0)
    r = np.zeros(a.shape + (4,), np.uint8)
    if outline: r[o] = OUT + (255,)
    r[a] = tuple(col) + (255,)
    return Image.fromarray(r, 'RGBA')
def grade0(im): return ImageEnhance.Contrast(ImageEnhance.Color(im.convert('RGB')).enhance(1.35)).enhance(1.10)
def grade(im):
    """bloom (cahaya terang merembes), bayangan ke ungu-biru, terang ke hangat, vinyet halus, lalu kontras"""
    im = im.convert('RGB'); a = np.asarray(im, float) / 255; h, w = a.shape[:2]; L = a.max(-1, keepdims=True); g = Image.fromarray((a * np.clip((L - .82) / .18, 0, 1) * 255).astype(np.uint8))
    for r, k in ((w * .012, .16), (w * .05, .22)): a = 1 - (1 - a) * (1 - np.asarray(g.filter(ImageFilter.GaussianBlur(r)), float) / 255 * k)
    L = (a @ [.3, .6, .1])[..., None]; a = a + (1 - L)**3 * [.010, -.004, .040] + L**2 * [.030, .012, -.030]
    y, x = np.mgrid[0:h, 0:w]; a = a * (1 - .22 * np.clip(np.hypot((x / w - .5) * 1.1, y / h - .5) - .28, 0, 1)[..., None] / .45)
    return grade0(Image.fromarray((a.clip(0, 1) * 255).astype(np.uint8)))
def debu(im, t=0, n=26, y0=0, y1=None, c=((255, 244, 214), (255, 215, 150)), seed=3):
    """partikel debu melayang satu piksel, berkelip; dipanggil sesudah pixelize, sebelum teks"""
    p = im.load(); y1 = y1 or im.height
    for i in range(n):
        r = random.Random(i * 7 + seed); k = (r.random() + t * r.uniform(.02, .05)) % 1; x = int(im.width * r.random() + 5 * math.sin(t * r.uniform(.4, 1.) + i)) % im.width; y = int(y1 - k * (y1 - y0 - 1)) - 1; v = math.sin(math.pi * k) * (.5 + .5 * math.sin(t * r.uniform(1.5, 3) + i * 2.1))
        if v < .22: continue
        q = p[x, y]
        if sum(q) > 560: continue
        f = .85 if v > .6 else .45; p[x, y] = tuple(int(a + (b - a) * f) for a, b in zip(q, c[i % 2]))
        if v > .8 and i % 5 == 0 and 0 < x < im.width - 1 and y0 < y < y1 - 1:
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)): z = p[x + dx, y + dy]; p[x + dx, y + dy] = tuple(int(a + (b - a) * .35) for a, b in zip(z, c[i % 2]))
    return im
def vapor(im, t, src, a=1., seed=0, up=230, n=26, spread=70, drift=0):
    """uap digambar bergaya: gumpalan tembus pandang (aslinya tidak terlihat)"""
    L = Image.new('L', im.size); d = ImageDraw.Draw(L)
    for i in range(n):
        r = random.Random(i + seed); x0, y0 = src[i % len(src)]; k = (t * .33 + r.random()) % 1; s = r.uniform(9, 20) * (.5 + k); x = x0 + math.sin(t * 1.6 + i * 1.3 + k * 5) * spread * .32 * k + r.uniform(-spread, spread) * k + drift * k; y = y0 - k * up
        v = int(175 * a * math.sin(math.pi * k)**.7); m = Image.new('L', im.size); ImageDraw.Draw(m).ellipse((x - s, y - s * .85, x + s, y + s * .85), fill=v); L = Image.fromarray(np.maximum(np.array(L), np.array(m)))
    f = 3 if im.width != W else 8 / 3; w, h = round(im.width / f), round(im.height / f); m = np.array(L.filter(ImageFilter.GaussianBlur(4)).resize((w, h), Image.BOX)) / 255.
    b = np.tile(BAYER, (h // 4 + 1, w // 4 + 1))[:h, :w]; A = np.zeros((h, w, 4), np.uint8)      # dithering Bayer, 3 warna, tepi tegas
    for lo, c in ((.10, (92, 196, 190)), (.34, (150, 240, 214)), (.58, (232, 255, 240))): A[m > lo + b * .26] = c + (255,)
    VAP.append(Image.fromarray(A, 'RGBA')); return im
VAP = []
def small2(im):
    o = small(im) if im.width == W else small(im, im.width // 3, im.height // 3)
    while VAP: v = VAP.pop(0); o.paste(v, (0, 0), v)
    return o
def beat(t):      # hentakan mengikuti ketukan musik.py
    if not (4.8 <= t < 10.4 or 12.3 <= t < 23.5 or 25.42 <= t < 27.3): return 0
    return math.exp(-7 * (((t - 12.3) / (60 / 128)) % 1)) * (1 if t >= 12.3 else .5)
def raw(t):
    n = min(15 * DUR - 1, int(t * 15 + 1e-6)); im = grade(Image.open(f'{EP}/3d/{n:04d}.png')).resize((W, H), Image.BICUBIC)
    if hasattr(M, 'efek'): im = M.efek(im, t)
    for a, b in getattr(M, 'GUNCANG', ()):
        if a <= t < b: q = random.Random(int(t * 30)); z = 1.04; w, h = W / z, H / z; x = min(max((W - w) / 2 + q.uniform(-6, 6), 0), W - w); y = min(max((H - h) / 2 + q.uniform(-6, 6), 0), H - h); im = im.resize((W, H), Image.BICUBIC, (x, y, x + w, y + h))
    return im
PW, PH = 135, 240          # kisi piksel: 1 piksel = 8x8 di 1080x1920
def small(i, w=PW, h=PH):
    """perkecil + garis tepi gelap"""
    i = i.filter(ImageFilter.MedianFilter(3)).filter(ImageFilter.UnsharpMask(2, 110, 2)); a = np.array(i.resize((w, h), Image.BOX)).astype(float); L = a.mean(-1)
    m = ((np.array(Image.fromarray(L.astype(np.uint8)).filter(ImageFilter.MaxFilter(3))).astype(float) - L) > 48)[..., None]
    return Image.fromarray(np.where(m, a * .45 + np.array([24, 12, 40]) * .55, a).clip(0, 255).astype(np.uint8))
def mkpal(ims, n=32):
    tot = sum(i.width for i in ims); sh = Image.new('RGB', (tot, max(i.height for i in ims))); x = 0
    for i in ims: sh.paste(i, (x, 0)); x += i.width
    q = sh.quantize(n, Image.MEDIANCUT, kmeans=3); pal = np.array(q.getpalette()[:n * 3]).reshape(-1, 3).astype(float); g = np.arange(64) * 4 + 2.
    c = np.stack(np.meshgrid(g, g, g, indexing='ij'), -1).reshape(-1, 3); lut = np.zeros(len(c), np.uint8)
    for i in range(0, len(c), 16384): lut[i:i + 16384] = (((c[i:i + 16384, None] - pal[None]) * W8)**2).sum(-1).argmin(1)
    return lut, pal.astype(np.uint8)
def pixelize(im, LP):
    lut, pal = LP; h, w = im.height, im.width; b = np.tile(BAYER - .47, (h // 4 + 1, w // 4 + 1))[:h, :w, None]
    a = ((np.array(im).astype(float) + b * 16).clip(0, 255) / 4).astype(int); return Image.fromarray(pal[lut[(a[..., 0] * 64 + a[..., 1]) * 64 + a[..., 2]]])
def text(im, s, x, y, c=WHITE, sc=1): sp = tsp(s, c, sc); im.paste(sp, (int(x - sp.width / 2 + .5), int(y - 2)), sp)
def cap(im, t, t0, t1, a, b, c=YEL):
    if not t0 <= t < t1: return
    k = ease(t, t0, t0 + .22) if t0 > 0 else 1; k -= ease(t, t1 - .18, t1) if t1 < DUR else 0; dy = -int((1 - k) * 64) - round(1.4 * beat(t)); A = np.array(im); y0, y1 = max(0, 30 + dy), max(0, 60 + dy)
    A[y0:y1] = (18, 10, 34)
    if y1: A[y1 - 1:y1] = c
    im.paste(Image.fromarray(A)); text(im, a, PW / 2, 34 + dy); text(im, b, PW / 2, 47 + dy, c)
def cross(im, cx, cy, s, k):
    d = ImageDraw.Draw(im); n = int(2 * s)
    for w, c in ((2, OUT), (1, RED)):
        for i in range(n + 1):
            for q, on in ((i, i <= n * min(1, k * 2)), (n - i, i <= n * max(0, k * 2 - 1))):
                if on and k > 0: d.rectangle((cx - s + q - w, cy - s + i - w, cx - s + q + w, cy - s + i + w), fill=c)
def chip(im, t, a, b, s, y, c=WHITE):
    if not a <= t < b: return
    n = int(len(s) * ease(t, a, a + .35)); w = len(s) * 8
    if n: d = ImageDraw.Draw(im); x = (PW - w) // 2; d.rectangle((x - 4, y - 4, x + w + 2, y + 10), fill=(18, 10, 34), outline=c); sp = tsp(s[:n], c, 1); im.paste(sp, (x - 3, y - 2), sp)
LP = {}
def lut_for(t):      # tiap adegan punya palet 28 warna sendiri
    k = next(i for i, (e, _) in enumerate(M.SHOT) if t < e)
    if k not in LP: LP[k] = mkpal([small2(raw(q)) for q in M.SHOT[k][1]], 28)
    return LP[k]
def frame(n):
    t = n / FPS; im = pixelize(small2(raw(t)), lut_for(t))
    if getattr(M, 'DEBU', 26): debu(im, t, getattr(M, 'DEBU', 26))
    if hasattr(M, 'tempel'): M.tempel(im, t)
    n = round(2 * beat(t))
    if n: im = Image.fromarray(np.pad(np.array(im)[n:], ((0, n), (0, 0), (0, 0)), mode='edge'))
    return M.hud(im, t).tobytes()
def mulai(folder):
    global EP, M; EP = os.path.abspath(folder); sys.modules['komposit'] = sys.modules[__name__]; s = importlib.util.spec_from_file_location('teks', EP + '/teks.py'); M = importlib.util.module_from_spec(s); s.loader.exec_module(M)
if __name__ == '__main__':
    mulai(sys.argv[1])
    if sys.argv[2] == 'cek':
        ts = [float(a) for a in sys.argv[4:]]; sh = Image.new('RGB', (PW * len(ts), PH)); [sh.paste(Image.frombytes('RGB', (PW, PH), frame(int(t * FPS))), (i * PW, 0)) for i, t in enumerate(ts)]; sh.resize((sh.width * 3, sh.height * 3), 0).save(sys.argv[3]); sys.exit()
    kurang = [n for n in range(15 * DUR) if not os.path.exists(f'{EP}/3d/{n:04d}.png')]
    if kurang: sys.exit(f'GAGAL: {len(kurang)} frame 3D belum ada, mis. {kurang[:5]}')
    [lut_for(a[0]) for _, a in M.SHOT]
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{PW}x{PH}', '-r', str(FPS), '-i', '-', '-i', f'{EP}/musik.wav', '-vf', 'scale=1080:1920:flags=neighbor,format=yuv420p', '-c:v', 'libx264', '-preset', 'fast', '-b:v', '9M', '-maxrate', '14M', '-bufsize', '20M', '-af', 'lowpass=f=17000,volume=-0.8dB', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-t', str(DUR), '-movflags', '+faststart', f'{EP}/video.mp4'], stdin=subprocess.PIPE)
    with Pool() as pool:
        for b in pool.imap(frame, range(FPS * DUR), 6): p.stdin.write(b)
    p.stdin.close(); sys.exit(p.wait())
