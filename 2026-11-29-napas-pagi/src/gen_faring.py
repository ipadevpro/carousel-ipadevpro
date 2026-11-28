"""Jalur A · personifikasi + maskot · sistem desain v2 (Impeccable, 14 Nov 2026).
Pakai: salin file ini ke <folder>/src/, ganti isi daftar A (6 slide) dan maskot/ilustrasi bila tokohnya lain, lalu
  python3 gen_faring.py <outdir>     -> s1.html..s6.html
  node template/render_html.js <outdir> <outdir>   -> slide1..6.jpg (1080x1350)
Aturan sistem ada di PIPELINE.md bagian "Sistem desain v2".
Contoh lengkap: Leptin (2026-11-14). Maskot: flat 3 nada, outline tinta 7px, bayangan datar #BCCADA.
SOFT SELLING RPP (Senin/Rabu/Jumat): taruh RPP_LINE di bawah kartu CTA slide 6 (lihat contoh di bawah, tinggal aktifkan).
"""
import os, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))

INK = "#1B1B1F"; GREY = "#5E594E"; RED = "#B5483A"; PAPER = "#FBF3DF"; CARD = "#FFFDF6"; HLC = "#FFE14D"

# ---------- ilustrasi ----------
INK = "#1B1B1F"

def ban(cx, cy, r):
    a = 0.7071 * r
    return f'<g fill="none" stroke-linecap="round"><circle cx="{cx}" cy="{cy}" r="{r}" stroke="#1B1B1F" stroke-width="30"/><line x1="{cx-a}" y1="{cy-a}" x2="{cx+a}" y2="{cy+a}" stroke="#1B1B1F" stroke-width="30"/><circle cx="{cx}" cy="{cy}" r="{r}" stroke="#B5483A" stroke-width="20"/><line x1="{cx-a}" y1="{cy-a}" x2="{cx+a}" y2="{cy+a}" stroke="#B5483A" stroke-width="20"/></g>'

def epi(x, y, s, eyes):
    return f'''<g transform="translate({x} {y}) scale({s})">
<circle cx="150" cy="240" r="100" fill="#9A6414" transform="translate(9 9)"/>
<circle cx="150" cy="240" r="100" fill="#F2B73D" stroke="#1B1B1F" stroke-width="7"/>
<path d="M 82 215 C 86 180 108 160 130 152" fill="none" stroke="#FFE9A8" stroke-width="12" stroke-linecap="round"/>
<g transform="translate(-108 -4)">{eyes}</g></g>'''

def _eyes(dy=0, brow=False):
    b = '<path d="M 205 165 L 238 177 M 305 165 L 272 177" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>' if brow else ''
    return f'<circle cx="238" cy="220" r="25" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/><circle cx="278" cy="220" r="25" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/><circle cx="243" cy="{225+dy}" r="10" fill="#1B1B1F"/><circle cx="283" cy="{225+dy}" r="10" fill="#1B1B1F"/><circle cx="246" cy="{221+dy}" r="3" fill="#FFFDF6"/><circle cx="286" cy="{221+dy}" r="3" fill="#FFFDF6"/>{b}'

def e_calm(): return _eyes() + '<path d="M 240 282 Q 258 296 276 282" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'
def e_worried(): return _eyes(2, True) + '<path d="M 240 296 Q 258 278 276 296" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'
def e_happy(): return '<path d="M 218 228 Q 238 200 258 228 M 262 228 Q 282 200 302 228" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/><path d="M 236 276 Q 258 304 282 276" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>'

drum = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"><path d="M 150 250 L 95 300" fill="none" stroke-width="16"/><circle cx="84" cy="300" r="12" fill="#FFFDF6"/><circle cx="104" cy="312" r="12" fill="#FFFDF6"/><path d="M 130 70 C 200 60 230 140 190 210 C 160 255 110 250 90 215 C 65 170 80 80 130 70 Z" fill="#D98B3A"/><path d="M 120 100 C 140 90 175 100 180 130" fill="none" stroke="#F4C27A" stroke-width="10"/></g>"""
syr = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"><rect x="95" y="90" width="70" height="150" rx="8" fill="#FFFDF6"/><rect x="108" y="150" width="44" height="82" fill="#F2B73D" stroke-width="0"/><rect x="95" y="90" width="70" height="150" rx="8" fill="none"/><path d="M 80 90 L 180 90 M 130 90 L 130 40 M 105 40 L 155 40" fill="none"/><path d="M 130 240 L 130 306" fill="none" stroke-width="6"/><path d="M 100 130 L 125 130 M 100 160 L 125 160 M 100 190 L 125 190" fill="none" stroke-width="5"/></g>"""

def ban_pair(w=790, h=350, shadow="#BCCADA"):
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 790 350" role="img" aria-label="Paha ayam dan jarum suntik dicoret">
<ellipse cx="260" cy="330" rx="110" ry="12" fill="{shadow}"/><ellipse cx="525" cy="330" rx="110" ry="12" fill="{shadow}"/>
<g transform="translate(130 0)">{drum}</g><g transform="translate(400 0)">{syr}</g>{ban(260,190,110)}{ban(525,190,110)}</svg>'''

def mascot(size, eyes, shadow="#BCCADA"):
    """Maskot sendiri dalam kotak persegi size x size."""
    return f'''<svg width="{size}" height="{size}" viewBox="0 0 300 300" role="img" aria-label="Leptin">
<ellipse cx="150" cy="266" rx="105" ry="12" fill="{shadow}"/>{epi(0,-100,1,eyes)}</svg>'''

CSS = f"""
*{{box-sizing:border-box;margin:0}} body{{margin:0}}
.pg{{position:relative;width:1080px;height:1350px;overflow:hidden;background-color:{PAPER};
 background-image:repeating-linear-gradient(to bottom,transparent 0,transparent 71px,rgba(120,150,185,.16) 71px,rgba(120,150,185,.16) 73px);
 background-position:0 40px;font-family:'Inter',system-ui,sans-serif;color:{INK};-webkit-font-smoothing:antialiased}}
.pg.band{{background-color:{HLC};background-image:none}}
.margin{{position:absolute;left:120px;top:0;width:3px;height:1350px;background:{RED};opacity:.55}}
.band .margin{{background:{INK};opacity:.18}}
.hole{{position:absolute;left:40px;width:36px;height:36px;border-radius:18px;background:#E6DDC6}}
.band .hole{{background:#F0CF3A}}
.top{{position:absolute;left:176px;right:88px;top:64px;display:flex;justify-content:space-between;font-size:26px;font-weight:700;letter-spacing:-.01em}}
.top .h{{color:{RED}}} .top .n{{color:{GREY};font-variant-numeric:tabular-nums}}
.band .top .h{{color:{INK}}} .band .top .n{{color:{INK};opacity:.6}}
.body{{position:absolute;left:176px;right:88px;top:184px;bottom:150px;display:flex;flex-direction:column}}
.body>*{{flex-shrink:0}} .grow{{flex:1 1 auto}}
.foot{{position:absolute;left:176px;right:88px;bottom:62px;font-size:28px;font-weight:600;color:{GREY}}}
.note{{position:absolute;left:176px;right:88px;bottom:52px;font-size:23px;line-height:1.4;font-weight:500;color:{GREY}}}
/* skala tipe: 6 peran tetap */
.display{{font-size:96px;line-height:.98;font-weight:900;letter-spacing:-.035em;text-transform:uppercase;text-wrap:balance}}
.title{{font-size:68px;line-height:1.06;font-weight:800;letter-spacing:-.03em;text-wrap:balance}}
.lead{{font-size:44px;line-height:1.36;font-weight:500;letter-spacing:-.012em;text-wrap:pretty}}
.text{{font-size:38px;line-height:1.45;font-weight:500;letter-spacing:-.008em;text-wrap:pretty}}
.small{{font-size:32px;line-height:1.42;font-weight:500;color:{GREY};text-wrap:pretty}}
.label{{font-size:30px;line-height:1.2;font-weight:800;color:{RED};letter-spacing:-.005em}}
.red{{color:{RED}}} .grey{{color:{GREY}}} .nw{{white-space:nowrap}}
.hl{{background:linear-gradient(transparent 14%,{HLC} 14%,{HLC} 90%,transparent 90%);padding:0 .12em;margin:0 -.12em;
 -webkit-box-decoration-break:clone;box-decoration-break:clone}}
.g8{{height:8px}} .g16{{height:16px}} .g24{{height:24px}} .g32{{height:32px}} .g40{{height:40px}} .g56{{height:56px}} .g72{{height:72px}} .g96{{height:96px}}
.steps{{display:flex;flex-direction:column;gap:52px}}
.step{{display:grid;grid-template-columns:64px 1fr;column-gap:30px;align-items:start}}
.num{{width:64px;height:64px;border-radius:32px;background:{RED};color:{PAPER};display:flex;align-items:center;justify-content:center;
 font-size:34px;font-weight:800;font-variant-numeric:tabular-nums;margin-top:2px}}
.item{{display:flex;flex-direction:column;gap:12px}}
.rule{{height:2px;background:{INK};opacity:.10}}
.card{{background:{CARD};border-radius:28px;padding:40px 44px;box-shadow:0 1px 0 rgba(27,27,31,.06),0 18px 40px -12px rgba(27,27,31,.18)}}
.bubble{{position:relative;background:{CARD};border-radius:28px;padding:26px 34px;font-size:34px;line-height:1.2;font-weight:800;
 box-shadow:0 1px 0 rgba(27,27,31,.06),0 14px 30px -10px rgba(27,27,31,.18)}}
.bubble:before{{content:"";position:absolute;left:-18px;top:50%;margin-top:-14px;border:14px solid transparent;border-right:20px solid {CARD};border-left:0}}
.row{{display:flex;align-items:center;gap:28px}}
.dot{{flex:0 0 14px;width:14px;height:14px;border-radius:7px;background:{RED};margin-top:20px}}
.bul{{display:grid;grid-template-columns:14px 1fr;column-gap:26px}}
.rpp{{font-size:28px;line-height:1.4;font-weight:600;color:{GREY};text-wrap:pretty}} .rpp b{{color:{INK};font-weight:800}}
.quote{{font-size:64px;line-height:1.12;font-weight:800;letter-spacing:-.03em;text-wrap:balance}}
"""

def page(n, inner, foot="", band=False, bottom=150):
    holes = "".join(f'<div class="hole" style="top:{t}px"></div>' for t in (186, 648, 1110))
    return f'''<!doctype html><html lang="id"><head><meta charset="utf-8"><title>Slide {n}</title><style>{CSS}</style></head><body>
<div class="pg{' band' if band else ''}"><div class="margin"></div>{holes}
<div class="top"><span class="h">@ipadevpro <span style="color:#5E594E;font-weight:600">· {SERI}</span></span><span class="n">{n}/6</span></div>
<div class="body" style="bottom:{bottom}px">{inner}</div>{foot}</div></body></html>'''


SERI = 'Seri Jangan Dulu'   # nama seri tetap untuk semua carousel jalur A
hl = lambda t: f'<span class="hl">{t}</span>'
SWIPE_A = '<div class="foot">Geser untuk tahu kenapa →</div>'

mega = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"><path d="M 70 150 L 170 96 L 170 266 L 70 212 Z" fill="#E35D4F"/><rect x="40" y="148" width="34" height="66" rx="8" fill="#FFFDF6"/><path d="M 100 214 L 112 272 Q 114 282 126 280 L 136 278 Q 146 276 144 266 L 134 230" fill="#FFFDF6"/><path d="M 196 140 Q 214 180 196 222" fill="none"/><path d="M 222 116 Q 252 180 222 246" fill="none"/></g>"""



# ===== Bakteri Anaerob Lidah / Si Penghuni Pangkal Lidah (2026-11-29, jalur A pagi, Minggu: SOFT_SELLING False) =====
# Sumber: thread Threads 18112530952930912 (28 Nov, 142.944 views, 106,8x). Maskot: bakteri batang ungu, flat 3 nada.
SOFT_SELLING = False
RPP_LINE = ''

def bact(x, y, s, eyes):
    return f'''<g transform="translate({x} {y}) scale({s})">
<path d="M 60 250 Q 40 300 20 296 M 240 250 Q 262 300 282 292" fill="none" stroke="#1B1B1F" stroke-width="8" stroke-linecap="round"/>
<rect x="44" y="160" width="212" height="160" rx="80" fill="#5E3F86" transform="translate(9 9)"/>
<rect x="44" y="160" width="212" height="160" rx="80" fill="#9B7BC9" stroke="#1B1B1F" stroke-width="7"/>
<circle cx="90" cy="290" r="9" fill="#7E5FB0"/><circle cx="214" cy="292" r="7" fill="#7E5FB0"/><circle cx="232" cy="200" r="6" fill="#7E5FB0"/>
<path d="M 76 220 C 80 196 96 182 118 176" fill="none" stroke="#D6C4F0" stroke-width="12" stroke-linecap="round"/>
<g transform="translate(-108 2)">{eyes}</g></g>'''

def mascot(size, eyes, shadow="#BCCADA"):
    return f'''<svg width="{size}" height="{size}" viewBox="0 0 300 300" role="img" aria-label="Bakteri lidah berbentuk batang ungu">
<ellipse cx="150" cy="282" rx="105" ry="12" fill="{shadow}"/>{bact(0,-50,1,eyes)}</svg>'''

spoon = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"><path d="M 172 150 L 330 300" fill="none" stroke-width="30"/><path d="M 172 150 L 330 300" fill="none" stroke="#C9CDD3" stroke-width="16"/><ellipse cx="128" cy="108" rx="70" ry="52" transform="rotate(42 128 108)" fill="#C9CDD3"/><path d="M 98 82 Q 112 70 132 74" fill="none" stroke="#FFFDF6" stroke-width="10"/></g>"""
tongue = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"><path d="M 60 90 L 220 90 L 220 190 Q 220 290 140 290 Q 60 290 60 190 Z" fill="#E98A93"/><path d="M 140 110 L 140 230" fill="none" stroke="#B85A64"/><path d="M 92 150 L 120 170 M 188 150 L 160 170 M 100 200 L 124 214" fill="none" stroke="#B5483A" stroke-width="8"/></g>"""

def ban_pair(w=790, h=350, shadow="#BCCADA"):
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 790 350" role="img" aria-label="Sendok dan lidah yang dikerik sampai luka, dicoret">
<ellipse cx="260" cy="330" rx="110" ry="12" fill="{shadow}"/><ellipse cx="525" cy="330" rx="110" ry="12" fill="{shadow}"/>
<g transform="translate(150 72) scale(0.6)">{spoon}</g><g transform="translate(385 10)">{tongue}</g>{ban(260,190,110)}{ban(525,190,110)}</svg>'''

A = []
A.append(page(1, f'''
<div class="title" style="font-size:76px">Anak yang napasnya bau saat baru bangun tidur {hl("bukan anak yang jorok.")}</div>
<div class="g40"></div>
<div class="lead red" style="font-weight:700">Dan lidahnya jangan dikerik pakai sendok sampai luka.</div>
<div class="grow"></div>
<div style="display:flex;justify-content:center">{ban_pair(840,372)}</div>''', SWIPE_A))
A.append(page(2, f'''
<div class="label">Namaku Bakteri Anaerob Lidah. Julukanku Si Penghuni Pangkal Lidah.</div>
<div class="g24"></div>
<div class="display" style="font-size:84px">Kamu mengira dia jorok.</div>
<div class="g24"></div>
<div class="title">{hl("Malam selalu giliranku.")}</div>
<div class="g40"></div>
<div class="text">Aku tinggal di celah kecil di bagian belakang lidah, tempat yang jarang terkena udara. Aku makan sisa protein kecil di mulut, lalu menghasilkan gas yang baunya seperti telur busuk.</div>
<div class="grow"></div>
<div class="row">{mascot(240, e_calm())}<div class="small" style="max-width:420px">Sikat gigi semalam sudah benar. Aku tetap datang.</div></div>'''))
A.append(page(3, f'''
<div class="display" style="font-size:84px">Kenapa “jorok” itu {hl("keliru?")}</div>
<div class="g56"></div>
<div class="item"><div class="label">Saat tidur, ludah bekerja jauh lebih pelan</div><div class="text">Ludah adalah musuh terbesarku: ia membilasku dan membawa oksigen. Tanpa ludah selama tidur, aku berpesta. Hampir semua orang mengalaminya.</div></div>
<div class="g32"></div><div class="rule"></div><div class="g32"></div>
<div class="item"><div class="label">Sendok keras tidak menyelesaikan apa-apa</div><div class="text">Seperti lantai berdebu yang digosok amplas: debunya hilang sebentar, lantainya rusak. Lidah yang dikerik sampai perih justru terluka.</div></div>
<div class="grow" style="min-height:48px"></div>
<div class="lead red" style="font-weight:700">Anak yang ditertawakan bisa mulai menutup mulut saat bicara di sekolah.</div>'''))
A.append(page(4, f'''
<div class="display">Wahai {hl("guru:")}</div>
<div class="g56"></div>
<div class="steps">
<div class="step"><div class="num">1</div><div class="text"><b>Hindari menjadikan bau mulut murid</b> bahan candaan di depan kelas.</div></div>
<div class="step"><div class="num">2</div><div class="text"><b>Ingatkan seisi kelas</b> untuk minum air di pagi hari, bukan menunjuk satu anak.</div></div>
<div class="step"><div class="num">3</div><div class="text">Bila bau mulut seorang murid sangat kuat sepanjang hari, <b>sampaikan ke orang tua secara pribadi</b> dan lembut.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, e_calm())}<div class="bubble">Aku ada di mulut<br>hampir semua orang.</div></div>'''))
A.append(page(5, f'''
<div class="display" style="font-size:88px">Untuk {hl("Ayah dan Bunda:")}</div>
<div class="g56"></div>
<div class="steps" style="gap:36px">
<div class="bul"><div class="dot"></div><div class="text">Bau mulut saat bangun tidur itu umum. Cukup ajak anak minum air, sarapan, dan sikat gigi.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Jangan mengerik lidah anak dengan sendok atau benda keras sampai luka. Sikat pelan sudah cukup.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Periksakan bila bau bertahan sepanjang hari, gusi sering berdarah, atau keluar cairan berbau dari satu lubang hidung.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, e_worried())}<div class="bubble">Air dan sikat pelan,<br>bukan sendok.</div></div>'''))
A.append(page(6, f'''
<div class="lead" style="font-size:40px">Aku tidak akan pernah benar-benar pergi. Aku bagian dari mulutmu, sama seperti ribuan mikroba lain.</div>
<div class="g40"></div>
<div class="title" style="font-size:60px">Beri ludah kesempatan bekerja. {hl("Kamu tidak jorok. Kamu hanya baru bangun.")}</div>
<div class="g24"></div>
<div class="lead red" style="font-weight:700">Salam dari pangkal lidah, Bakteri Anaerob.</div>
<div class="grow"></div>
<div class="row" style="gap:20px"><div class="card" style="flex:1"><div class="lead" style="font-weight:800;font-size:40px;line-height:1.2">Simpan, kirim, lalu follow untuk mitos berikutnya.</div>{RPP_LINE}</div>{mascot(170, e_happy())}</div>''',
'<div class="note">Ceritanya fiksi, dan bakteri tidak berbicara. Bakteri di mulut terdiri dari banyak jenis, bukan satu tokoh. Yang nyata: bau mulut pagi sangat umum, terkait aliran ludah yang turun saat tidur dan senyawa sulfur dari bakteri. Bau yang menetap perlu diperiksa.</div>', bottom=250))

os.makedirs(OUT, exist_ok=True)
for i, s in enumerate(A, 1): open(os.path.join(OUT, f"s{i}.html"), "w").write(s)
