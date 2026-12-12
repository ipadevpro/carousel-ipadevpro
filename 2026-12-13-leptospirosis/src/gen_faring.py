"""Jalur A · personifikasi + maskot · sistem desain v2 (Impeccable, 14 Nov 2026).
Pakai: salin file ini ke <folder>/src/, ganti isi daftar A (6 slide) dan maskot/ilustrasi bila tokohnya lain, lalu
  python3 gen_faring.py <outdir>     -> s1.html..s6.html
  node template/render_html.js <outdir> <outdir>   -> slide1..6.jpg (1080x1350)
Aturan sistem ada di PIPELINE.md bagian "Sistem desain v2".
Maskot: flat 3 nada, outline tinta 7px, bayangan datar #BCCADA.
"""
import os, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))

INK = "#1B1B1F"; GREY = "#5E594E"; RED = "#B5483A"; PAPER = "#FBF3DF"; CARD = "#FFFDF6"; HLC = "#FFE14D"

# ---------- ilustrasi: Leptospira / Si Spiral dari Genangan ----------
def ban(cx, cy, r):
    a = 0.7071 * r
    return f'<g fill="none" stroke-linecap="round"><circle cx="{cx}" cy="{cy}" r="{r}" stroke="#1B1B1F" stroke-width="30"/><line x1="{cx-a}" y1="{cy-a}" x2="{cx+a}" y2="{cy+a}" stroke="#1B1B1F" stroke-width="30"/><circle cx="{cx}" cy="{cy}" r="{r}" stroke="#B5483A" stroke-width="20"/><line x1="{cx-a}" y1="{cy-a}" x2="{cx+a}" y2="{cy+a}" stroke="#B5483A" stroke-width="20"/></g>'

def _eyes(dy=0, brow=False):
    b = '<path d="M 205 165 L 238 177 M 305 165 L 272 177" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>' if brow else ''
    return f'<circle cx="238" cy="220" r="25" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/><circle cx="278" cy="220" r="25" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/><circle cx="243" cy="{225+dy}" r="10" fill="#1B1B1F"/><circle cx="283" cy="{225+dy}" r="10" fill="#1B1B1F"/><circle cx="246" cy="{221+dy}" r="3" fill="#FFFDF6"/><circle cx="286" cy="{221+dy}" r="3" fill="#FFFDF6"/>{b}'

def e_calm(): return _eyes() + '<path d="M 240 282 Q 258 296 276 282" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'
def e_worried(): return _eyes(2, True) + '<path d="M 240 296 Q 258 278 276 296" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'
def e_happy(): return '<path d="M 218 228 Q 238 200 258 228 M 262 228 Q 282 200 302 228" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/><path d="M 236 276 Q 258 304 282 276" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>'

TUBE_L = "M 96 178 C 80 132 64 128 56 160 C 50 186 38 196 30 180"
TUBE_R = "M 204 142 C 220 188 236 192 244 160 C 250 134 262 124 270 140"
HEAD = "M 150 82 C 200 82 232 116 232 162 C 232 208 200 242 150 242 C 100 242 68 208 68 162 C 68 116 100 82 150 82 Z"
def body(eyes):
    # bakteri spiral: flat 3 nada hijau, outline tinta 7px, bayangan datar
    tubes = f'<path d="{TUBE_L}" fill="none" stroke="#1B1B1F" stroke-width="40" stroke-linecap="round"/><path d="{TUBE_R}" fill="none" stroke="#1B1B1F" stroke-width="40" stroke-linecap="round"/><path d="{TUBE_L}" fill="none" stroke="#9CC9A0" stroke-width="26" stroke-linecap="round"/><path d="{TUBE_R}" fill="none" stroke="#9CC9A0" stroke-width="26" stroke-linecap="round"/>'
    return f'''<g transform="translate(8 8)"><path d="{TUBE_L}" fill="none" stroke="#5E9C68" stroke-width="40" stroke-linecap="round"/><path d="{TUBE_R}" fill="none" stroke="#5E9C68" stroke-width="40" stroke-linecap="round"/><path d="{HEAD}" fill="#5E9C68"/></g>
{tubes}
<path d="{HEAD}" fill="#9CC9A0" stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round"/>
<path d="M 92 136 C 98 114 114 100 134 96" fill="none" stroke="#CDE8CF" stroke-width="11" stroke-linecap="round"/>
<g transform="translate(-108 -84)">{eyes}</g>'''

def mascot(size, eyes, shadow="#BCCADA"):
    return f'''<svg width="{size}" height="{size}" viewBox="0 0 300 300" role="img" aria-label="Leptospira">
<ellipse cx="150" cy="284" rx="100" ry="12" fill="{shadow}"/>{body(eyes)}</svg>'''

oil = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">
<path d="M 104 70 L 156 70 L 156 112 C 196 124 200 150 200 176 L 200 252 Q 200 266 186 266 L 74 266 Q 60 266 60 252 L 60 176 C 60 150 64 124 104 112 Z" fill="#8A5A2B" stroke-width="0" transform="translate(9 9)"/>
<path d="M 104 70 L 156 70 L 156 112 C 196 124 200 150 200 176 L 200 252 Q 200 266 186 266 L 74 266 Q 60 266 60 252 L 60 176 C 60 150 64 124 104 112 Z" fill="#C98A4B"/>
<rect x="96" y="50" width="68" height="28" rx="8" fill="#B5483A"/>
<rect x="80" y="170" width="100" height="62" rx="8" fill="#FFFDF6"/>
<path d="M 96 192 L 164 192 M 96 212 L 146 212" stroke="#C98A4B" stroke-width="7"/>
<path d="M 76 160 L 76 240" stroke="#E2B07E" stroke-width="10"/></g>"""
hourglass = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">
<path d="M 78 78 L 182 78 L 182 96 C 182 140 140 150 140 168 C 140 186 182 196 182 240 L 182 258 L 78 258 L 78 240 C 78 196 120 186 120 168 C 120 150 78 140 78 96 Z" fill="#8FB0D0" stroke-width="0" transform="translate(9 9)"/>
<path d="M 78 78 L 182 78 L 182 96 C 182 140 140 150 140 168 C 140 186 182 196 182 240 L 182 258 L 78 258 L 78 240 C 78 196 120 186 120 168 C 120 150 78 140 78 96 Z" fill="#E4EFF9"/>
<path d="M 96 120 L 164 120 C 156 140 136 148 130 160 C 124 148 104 140 96 120 Z" fill="#F2B73D" stroke-width="0"/>
<path d="M 92 250 C 96 216 120 212 130 206 C 140 212 164 216 168 250 Z" fill="#F2B73D" stroke-width="0"/>
<rect x="62" y="64" width="136" height="20" rx="8" fill="#B58A3E"/><rect x="62" y="252" width="136" height="20" rx="8" fill="#B58A3E"/></g>"""

def ban_pair(w=790, h=350, shadow="#BCCADA"):
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 790 350" role="img" aria-label="Minyak urut dan jam pasir dicoret">
<ellipse cx="260" cy="330" rx="110" ry="12" fill="{shadow}"/><ellipse cx="525" cy="330" rx="110" ry="12" fill="{shadow}"/>
<g transform="translate(130 0)">{oil}</g><g transform="translate(395 0)">{hourglass}</g>{ban(260,190,110)}{ban(525,190,110)}</svg>'''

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

SOFT_SELLING = False   # jalur A2 selalu tanpa promosi produk
RPP_LINE = ''

# ===== Leptospira / Si Spiral dari Genangan (thread Threads 10 Des 2026) =====
A = []
A.append(page(1, f'''
<div class="title" style="font-size:66px">Anak yang demam dan betisnya nyeri beberapa hari setelah main air banjir {hl("bukan sekadar kecapekan.")}</div>
<div class="g40"></div>
<div class="lead red" style="font-weight:700">Betisnya jangan cuma diurut tukang pijat, lalu ditunggu sembuh.</div>
<div class="g32"></div>
<div class="small">Apalagi bila sepekan sebelumnya ia ikut kerja bakti membersihkan lumpur di sekolah.</div>
<div class="grow"></div>
<div style="display:flex;justify-content:center">{ban_pair(720,319)}</div>''', SWIPE_A))
A.append(page(2, f'''
<div class="label">Namaku Leptospira. Julukanku Si Spiral dari Genangan.</div>
<div class="g24"></div>
<div class="display" style="font-size:84px">Kamu mengira ini pegal.</div>
<div class="g24"></div>
<div class="title">{hl("Aku sudah sampai di ototnya.")}</div>
<div class="g40"></div>
<div class="text">Aku bakteri berbentuk spiral yang hidup di ginjal tikus dan keluar bersama air kencingnya. Saat banjir, aku terbawa genangan, lalu masuk lewat luka kecil di kulit, atau lewat mata, hidung, dan mulut.</div>
<div class="grow"></div>
<div class="row">{mascot(230, e_worried())}<div class="small" style="max-width:440px">Nyeri betisnya bukan karena mengangkat lumpur.</div></div>'''))
A.append(page(3, f'''
<div class="display" style="font-size:84px">Kenapa tidak boleh {hl("ditunggu?")}</div>
<div class="g56"></div>
<div class="item"><div class="label">Pijat tidak mengusirku</div><div class="text">Aku berenang ke otot, ke hati, ke ginjal. Nyeri di betis itu tanda aku sedang berada di ototnya.</div></div>
<div class="g32"></div><div class="rule"></div><div class="g32"></div>
<div class="item"><div class="label">Bila terlambat ditangani</div><div class="text">Aku bisa merusak ginjal dan hati, membuat kulit kuning, dan menyebabkan perdarahan.</div></div>
<div class="grow" style="min-height:48px"></div>
<div class="lead red" style="font-weight:700">Seperti tamu tak diundang yang pindah dari kamar ke kamar, sementara penghuninya mengira itu suara angin.</div>'''))
A.append(page(4, f'''
<div class="display">Wahai {hl("guru:")}</div>
<div class="g56"></div>
<div class="steps">
<div class="step"><div class="num">1</div><div class="text"><b>Saat kerja bakti setelah banjir</b>, minta murid memakai sepatu bot atau alas kaki tertutup dan sarung tangan, dan menutup luka.</div></div>
<div class="step"><div class="num">2</div><div class="text"><b>Jangan izinkan</b> murid bermain di genangan banjir.</div></div>
<div class="step"><div class="num">3</div><div class="text"><b>Sampaikan ke orang tua</b> bila beberapa hari kemudian ada murid demam dengan nyeri betis, agar menyebut riwayat banjir ke dokter.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, e_worried())}<div class="bubble">Aku bukan<br>pegal biasa.</div></div>'''))
A.append(page(5, f'''
<div class="display" style="font-size:88px">Untuk {hl("Ayah dan Bunda:")}</div>
<div class="g56"></div>
<div class="steps" style="gap:36px">
<div class="bul"><div class="dot"></div><div class="text">Bila anak demam dengan nyeri betis, mata merah, atau kulit kuning dalam beberapa minggu setelah terkena air banjir, <b>segera ke puskesmas atau dokter.</b></div></div>
<div class="bul"><div class="dot"></div><div class="text">Ceritakan riwayat terkena banjir atau lumpur.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Jangan andalkan pijat atau urut untuk nyeri betis yang disertai demam.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, e_calm())}<div class="bubble">Ceritakan soal<br>banjirnya.</div></div>'''))
A.append(page(6, f'''
<div class="lead">Aku bukan pegal yang biasa. Aku tamu kecil dari genangan.</div>
<div class="g56"></div>
<div class="title">Aku bisa dikalahkan {hl("bila dokter tahu cerita lengkapnya sejak awal.")}</div>
<div class="g24"></div>
<div class="lead red" style="font-weight:700">Salam, Leptospira.</div>
<div class="grow"></div>
<div class="row" style="gap:20px"><div class="card" style="flex:1"><div class="lead" style="font-weight:800;font-size:40px;line-height:1.2">Simpan, kirim ke guru yang mengatur kerja bakti, lalu follow untuk mitos berikutnya.</div>{RPP_LINE}</div>{mascot(170, e_happy())}</div>''',
'<div class="note">Ceritanya fiksi. Yang nyata: leptospirosis ditularkan lewat air atau tanah yang tercemar urine hewan, terutama tikus, dan kasusnya sering naik setelah banjir; nyeri betis dan mata merah adalah gejala yang sering disebut. Keterbatasan: gejalanya mirip dengue, tifus, atau flu, jadi diagnosis perlu pemeriksaan dokter.</div>', bottom=250))


os.makedirs(OUT, exist_ok=True)
for i, s in enumerate(A, 1): open(os.path.join(OUT, f"s{i}.html"), "w").write(s)
