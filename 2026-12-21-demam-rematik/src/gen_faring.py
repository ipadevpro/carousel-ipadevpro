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
SOFT_SELLING = False   # True pada hari Senin, Rabu, Jumat (WIB, tanggal tayang)
RPP_LINE = '<div class="g16"></div><div class="rpp">Guru yang waktunya habis di administrasi: <b>komentar RPP</b>, saya kirim link preview gratis lewat DM.</div>' if SOFT_SELLING else ''

# ---------- ilustrasi: Katup Mitral / Si Pintu Kecil di Jantung Kiri ----------
# katup merah muda: cincin bulat dengan dua daun pintu di bagian bawah
def body(eyes):
    return f'''<ellipse cx="159" cy="185" rx="118" ry="104" fill="#9E3A43"/>
<ellipse cx="150" cy="176" rx="118" ry="104" fill="#E0727A" stroke="#1B1B1F" stroke-width="7"/>
<path d="M 64 150 C 72 118 96 96 124 88" fill="none" stroke="#F6B6BA" stroke-width="12" stroke-linecap="round"/>
<path d="M 96 236 Q 122 214 150 236 Q 178 214 204 236 Q 178 262 150 248 Q 122 262 96 236 Z" fill="#FBE3E4" stroke="#1B1B1F" stroke-width="6" stroke-linejoin="round"/>
<path d="M 150 236 L 150 248" stroke="#1B1B1F" stroke-width="5"/>
<g transform="translate(-108 -76)">{eyes}</g>'''

def mascot(size, eyes, shadow="#BCCADA"):
    return f'''<svg width="{size}" height="{size}" viewBox="0 0 300 300" role="img" aria-label="Katup Mitral">
<ellipse cx="150" cy="288" rx="110" ry="10" fill="{shadow}"/>{body(eyes)}</svg>'''

# toples balsem hijau
balsem = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">
<rect x="49" y="149" width="180" height="130" rx="22" fill="#2E6B4A" stroke-width="0"/>
<rect x="40" y="140" width="180" height="130" rx="22" fill="#4FA36F"/>
<rect x="30" y="96" width="200" height="56" rx="14" fill="#F2B73D"/>
<rect x="70" y="176" width="120" height="62" rx="10" fill="#FFFDF6" stroke-width="5"/>
<path d="M 88 200 L 172 200 M 88 218 L 150 218" fill="none" stroke="#4FA36F" stroke-width="8"/>
<path d="M 56 170 C 58 160 64 152 72 148" fill="none" stroke="#A7DDB7" stroke-width="9"/></g>"""
# botol minyak urut
BT = "M 104 96 L 156 96 L 156 118 C 186 126 196 150 196 176 L 196 272 Q 196 286 182 286 L 78 286 Q 64 286 64 272 L 64 176 C 64 150 74 126 104 118 Z"
minyak = f"""<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"><path d="{BT}" fill="#8A5A12" stroke-width="0" transform="translate(9 9)"/><path d="{BT}" fill="#D9A03A"/><rect x="96" y="52" width="68" height="46" rx="8" fill="#B5483A"/><rect x="80" y="180" width="100" height="70" rx="8" fill="#FFFDF6" stroke-width="5"/><path d="M 96 205 L 164 205 M 96 226 L 146 226" fill="none" stroke="#B5483A" stroke-width="8"/><path d="M 82 160 C 86 146 94 136 104 130" fill="none" stroke="#F4D08A" stroke-width="10"/></g>"""

def ban_pair(w=790, h=350, shadow="#BCCADA"):
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 790 350" role="img" aria-label="Balsem dan minyak urut dicoret">
<ellipse cx="260" cy="330" rx="110" ry="12" fill="{shadow}"/><ellipse cx="525" cy="330" rx="110" ry="12" fill="{shadow}"/>
<g transform="translate(130 30)">{balsem}</g><g transform="translate(395 10)">{minyak}</g>{ban(260,190,110)}{ban(525,190,110)}</svg>'''

SOFT_SELLING = False   # Senin: jalur A pagi tanpa soft selling (hanya Selasa/Kamis/Sabtu)
RPP_LINE = ''

# ===== Katup Mitral / Si Pintu Kecil di Jantung Kiri (thread Threads 17 Des 2026, demam rematik) =====
A = []
A.append(page(1, f'''
<div class="title">Anak yang {hl("sendinya sakit berpindah-pindah,")} hari ini lutut besok siku, setelah radang tenggorokan, bukan sekadar pegal kecapekan.</div>
<div class="g40"></div>
<div class="lead red" style="font-weight:700">Jangan cuma diurut atau diolesi balsem.</div>
<div class="grow"></div>
<div style="display:flex;justify-content:center">{ban_pair(800,354)}</div>''', SWIPE_A))
A.append(page(2, f'''
<div class="label">Namaku Katup Mitral.<br>Julukanku Si Pintu Kecil di Jantung Kiri.</div>
<div class="g24"></div>
<div class="display" style="font-size:80px">Kamu mengira dia kebanyakan main bola.</div>
<div class="g24"></div>
<div class="title">{hl("Aku diam-diam ikut meradang.")}</div>
<div class="g40"></div>
<div class="text">Aku membuka dan menutup puluhan ribu kali sehari supaya darah mengalir satu arah. Aku kira aku tidak ada hubungannya dengan tenggorokan.</div>
<div class="grow"></div>
<div class="row">{mascot(240, e_worried())}<div class="small" style="max-width:440px">Lutut bengkak dan panas, lalu gantian siku. Ada demam. Beberapa minggu sebelumnya sakit tenggorokan.</div></div>'''))
A.append(page(3, f'''
<div class="display" style="font-size:84px">Kenapa diurut saja {hl("keliru?")}</div>
<div class="g56"></div>
<div class="item"><div class="label">Pasukan imun salah sasaran</div><div class="text">Kuman radang tenggorokan sudah pergi. Tapi pasukan imun yang dibentuk untuk melawannya keliru mengenali sendi, kulit, otak, dan aku.</div></div>
<div class="g32"></div><div class="rule"></div><div class="g32"></div>
<div class="item"><div class="label">Sendi sembuh, aku tidak selalu</div><div class="text">Bila serangan berulang, aku bisa menebal, kaku, dan bocor. Bertahun-tahun kemudian anak itu bisa mudah sesak dan lelah.</div></div>
<div class="grow" style="min-height:48px"></div>
<div class="lead red" style="font-weight:700">Seperti satpam yang salah mengenali pemilik rumah, lalu terus mendobrak pintu yang sama.</div>'''))
A.append(page(4, f'''
<div class="display">Wahai {hl("guru:")}</div>
<div class="g56"></div>
<div class="steps" style="gap:40px">
<div class="step"><div class="num">1</div><div class="text"><b>Murid sering absen karena sakit sendi</b> atau tampak cepat lelah setelah sakit? Sampaikan ke orang tua dengan rinci.</div></div>
<div class="step"><div class="num">2</div><div class="text"><b>Saat mengajar sistem peredaran darah,</b> pakai kisah ini untuk menjelaskan fungsi katup jantung.</div></div>
<div class="step"><div class="num">3</div><div class="text"><b>Murid dengan riwayat jantung rematik</b> mungkin perlu penyesuaian olahraga sesuai arahan dokter.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, e_calm())}<div class="bubble">Ceritakan detailnya<br>ke orang tua.</div></div>'''))
A.append(page(5, f'''
<div class="display" style="font-size:88px">Untuk {hl("Ayah dan Bunda:")}</div>
<div class="g56"></div>
<div class="steps" style="gap:36px">
<div class="bul"><div class="dot"></div><div class="text">Radang tenggorokan disertai demam sebaiknya diperiksakan. Bila dokter meresepkan antibiotik, habiskan sesuai anjuran.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Sendi bengkak, merah, panas yang berpindah-pindah disertai demam perlu ke dokter, bukan ke tukang urut.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Segera periksa bila anak sesak, berdebar, cepat lelah, nyeri dada, atau muncul gerakan tak terkendali di tangan atau wajah.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, e_worried())}<div class="bubble">Habiskan<br>antibiotiknya.</div></div>'''))
A.append(page(6, f'''
<div class="lead">Aku hanya pintu kecil yang ingin terus membuka dan menutup dengan rapi selama puluhan tahun.</div>
<div class="g40"></div>
<div class="title">Sendinya akan sembuh sendiri. {hl("Aku butuh seseorang yang sadar lebih cepat.")}</div>
<div class="g24"></div>
<div class="lead red" style="font-weight:700">Salam, Katup Mitral.</div>
<div class="grow"></div>
<div class="row" style="gap:20px"><div class="card" style="flex:1"><div class="lead" style="font-weight:800;font-size:40px;line-height:1.2">Simpan, kirim ke guru PJOK dan orang tua, lalu follow untuk mitos berikutnya.</div>{RPP_LINE}</div>{mascot(170, e_happy())}</div>''',
'<div class="note">Ceritanya fiksi; katup jantung tidak berbicara. Yang nyata: demam rematik terjadi setelah infeksi streptokokus grup A dan bisa merusak katup jantung, terutama bila berulang. Tidak semua nyeri sendi pada anak adalah demam rematik; kebanyakan penyebabnya ringan. Diagnosis lewat pemeriksaan dokter.</div>', bottom=250))

os.makedirs(OUT, exist_ok=True)
for i, s in enumerate(A, 1): open(os.path.join(OUT, f"s{i}.html"), "w").write(s)
