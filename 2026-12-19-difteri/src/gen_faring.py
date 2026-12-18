"""Jalur A · personifikasi + maskot · sistem desain v2 (Impeccable, 14 Nov 2026).
Pakai: salin file ini ke <folder>/src/, ganti isi daftar A (6 slide) dan maskot/ilustrasi bila tokohnya lain, lalu
  python3 gen_faring.py <outdir>     -> s1.html..s6.html
  node template/render_html.js <outdir> <outdir>   -> slide1..6.jpg (1080x1350)
Aturan sistem ada di PIPELINE.md bagian "Sistem desain v2".
Contoh lengkap: Leptin (2026-11-14). Maskot: flat 3 nada, outline tinta 7px, bayangan datar #BCCADA.
SOFT SELLING RPP (Selasa/Kamis/Sabtu, hanya jalur A pagi): taruh RPP_LINE di bawah kartu CTA slide 6 (lihat contoh di bawah, tinggal aktifkan).
"""
import os, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))

INK = "#1B1B1F"; GREY = "#5E594E"; RED = "#B5483A"; PAPER = "#FBF3DF"; CARD = "#FFFDF6"; HLC = "#FFE14D"

# ---------- ilustrasi: Setetes Air / Si Peledak Wajan ----------
def ban(cx, cy, r):
    a = 0.7071 * r
    return f'<g fill="none" stroke-linecap="round"><circle cx="{cx}" cy="{cy}" r="{r}" stroke="#1B1B1F" stroke-width="30"/><line x1="{cx-a}" y1="{cy-a}" x2="{cx+a}" y2="{cy+a}" stroke="#1B1B1F" stroke-width="30"/><circle cx="{cx}" cy="{cy}" r="{r}" stroke="#B5483A" stroke-width="20"/><line x1="{cx-a}" y1="{cy-a}" x2="{cx+a}" y2="{cy+a}" stroke="#B5483A" stroke-width="20"/></g>'

def _eyes(dy=0, brow=False):
    b = '<path d="M 205 165 L 238 177 M 305 165 L 272 177" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>' if brow else ''
    return f'<circle cx="238" cy="220" r="25" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/><circle cx="278" cy="220" r="25" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/><circle cx="243" cy="{225+dy}" r="10" fill="#1B1B1F"/><circle cx="283" cy="{225+dy}" r="10" fill="#1B1B1F"/><circle cx="246" cy="{221+dy}" r="3" fill="#FFFDF6"/><circle cx="286" cy="{221+dy}" r="3" fill="#FFFDF6"/>{b}'

def e_calm(): return _eyes() + '<path d="M 240 282 Q 258 296 276 282" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'
def e_worried(): return _eyes(2, True) + '<path d="M 240 296 Q 258 278 276 296" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'
def e_happy(): return '<path d="M 218 228 Q 238 200 258 228 M 262 228 Q 282 200 302 228" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/><path d="M 236 276 Q 258 304 282 276" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>'


# ---------- ilustrasi: Toksin Difteri / Si Racun dari Selaput Abu-Abu ----------
# gumpalan abu-abu berduri tumpul dengan selaput keabuan yang menempel
BLOB = "M 150 72 L 176 90 L 208 84 L 220 114 L 250 128 L 240 160 L 258 188 L 232 210 L 230 244 L 196 246 L 176 272 L 150 254 L 124 272 L 104 246 L 70 244 L 68 210 L 42 188 L 60 160 L 50 128 L 80 114 L 92 84 L 124 90 Z"
def body(eyes):
    return f'''<path d="{BLOB}" fill="#6E7378" stroke="#6E7378" stroke-width="10" stroke-linejoin="round" transform="translate(9 9)"/>
<path d="{BLOB}" fill="#A9B0B6" stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round"/>
<path d="M 86 196 C 84 166 96 136 118 120" fill="none" stroke="#D8DDE1" stroke-width="12" stroke-linecap="round"/>
<g transform="translate(-108 -44)">{eyes}</g>'''

def mascot(size, eyes, shadow="#BCCADA"):
    return f'''<svg width="{size}" height="{size}" viewBox="0 0 300 300" role="img" aria-label="Toksin Difteri">
<ellipse cx="150" cy="286" rx="100" ry="12" fill="{shadow}"/>{body(eyes)}</svg>'''

# koin kerokan
coin = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"><circle cx="138" cy="198" r="72" fill="#9A6414" stroke-width="0"/><circle cx="130" cy="190" r="72" fill="#F2B73D"/><circle cx="130" cy="190" r="48" fill="none" stroke="#C8902A" stroke-width="7"/><path d="M 82 160 C 92 140 108 130 124 128" fill="none" stroke="#FFE9A8" stroke-width="11"/></g>"""
# sendok untuk mengorek
SP = "M 130 40 C 166 40 184 76 184 108 C 184 140 162 158 142 162 L 142 262 Q 142 274 130 274 Q 118 274 118 262 L 118 162 C 98 158 76 140 76 108 C 76 76 94 40 130 40 Z"
sendok = f"""<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"><path d="{SP}" fill="#7C8794" stroke-width="0" transform="translate(9 9)"/><path d="{SP}" fill="#C9D2DB"/><ellipse cx="130" cy="104" rx="34" ry="44" fill="#E6ECF1"/><path d="M 108 92 C 110 78 118 68 128 64" fill="none" stroke="#FFFFFF" stroke-width="9"/></g>"""

def ban_pair(w=790, h=350, shadow="#BCCADA"):
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 790 350" role="img" aria-label="Koin kerokan dan sendok dicoret">
<ellipse cx="260" cy="330" rx="110" ry="12" fill="{shadow}"/><ellipse cx="525" cy="330" rx="110" ry="12" fill="{shadow}"/>
<g transform="translate(130 0)">{coin}</g><g transform="translate(395 0)">{sendok}</g>{ban(260,190,110)}{ban(525,190,110)}</svg>'''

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
SOFT_SELLING = False   # jalur A2 sore: selalu tanpa soft selling
RPP_LINE = ''

# ===== Toksin Difteri / Si Racun dari Selaput Abu-Abu (thread Threads 18 Des 2026, difteri) =====
A = []
A.append(page(1, f'''
<div class="title">Radang tenggorokan anak dengan {hl("selaput putih keabuan")} dan leher bengkak bukan amandel biasa atau “panas dalam”.</div>
<div class="g40"></div>
<div class="lead red" style="font-weight:700">Jangan dikerok, jangan dikorek selaputnya, jangan cuma diberi kecap dan jeruk nipis.</div>
<div class="grow"></div>
<div style="display:flex;justify-content:center">{ban_pair(840,372)}</div>
<div class="grow" style="max-height:60px"></div>''', SWIPE_A))
A.append(page(2, f'''
<div class="label">Namaku Toksin Difteri.<br>Julukanku Si Racun dari Selaput Abu-Abu.</div>
<div class="g24"></div>
<div class="display" style="font-size:84px">Kamu mengira ini panas dalam.</div>
<div class="g24"></div>
<div class="title">{hl("Aku sedang beredar diam-diam.")}</div>
<div class="g40"></div>
<div class="text">Aku racun buatan bakteri Corynebacterium diphtheriae di tenggorokan. Bakteri itu membuat selaput keabuan yang menempel kuat, dan aku ikut masuk ke aliran darah.</div>
<div class="grow"></div>
<div class="row">{mascot(240, e_worried())}<div class="small" style="max-width:440px">Demam, suara serak, susah menelan, lehernya tampak bengkak.</div></div>'''))
A.append(page(3, f'''
<div class="display" style="font-size:80px">Kenapa kerokan dan sendok {hl("keliru?")}</div>
<div class="g56"></div>
<div class="item"><div class="label">Selaput itu rumah bakteri</div><div class="text">Bila dikorek paksa, ia mudah berdarah dan tumbuh lagi. Kerokan di punggung tidak menyentuhku sama sekali.</div></div>
<div class="g32"></div><div class="rule"></div><div class="g32"></div>
<div class="item"><div class="label">Yang tak terlihat lebih berbahaya</div><div class="text">Selaput bisa meluas sampai menyumbat jalan napas. Aku bisa mengganggu irama jantung atau menyebabkan kelumpuhan, kadang beberapa minggu kemudian. Bakterinya menular lewat percikan batuk.</div></div>
<div class="grow" style="min-height:48px"></div>
<div class="lead red" style="font-weight:700">Ini bukan amandel biasa.<br>Ke IGD sekarang.</div>'''))
A.append(page(4, f'''
<div class="display">Wahai {hl("guru:")}</div>
<div class="g56"></div>
<div class="steps" style="gap:40px">
<div class="step"><div class="num">1</div><div class="text"><b>Murid demam dengan sakit menelan, suara serak, dan leher bengkak:</b> pisahkan dengan sopan dan hubungi orang tua.</div></div>
<div class="step"><div class="num">2</div><div class="text"><b>Dukung imunisasi di sekolah (BIAS)</b> dengan pesan yang tenang dan jujur.</div></div>
<div class="step"><div class="num">3</div><div class="text"><b>Bila ada kasus di sekolah,</b> ikuti arahan puskesmas soal pemeriksaan kontak, bukan sekadar meliburkan kelas.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, e_calm())}<div class="bubble">Pisahkan dengan sopan,<br>kabari orang tua.</div></div>'''))
A.append(page(5, f'''
<div class="display" style="font-size:88px">Untuk {hl("Ayah dan Bunda:")}</div>
<div class="g56"></div>
<div class="steps" style="gap:36px">
<div class="bul"><div class="dot"></div><div class="text">Radang tenggorokan dengan selaput putih keabuan, leher bengkak, suara serak, atau sesak: segera ke IGD.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Jangan dikorek selaputnya, jangan dikerok, jangan menunggu dengan ramuan.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Cek buku imunisasi anak. Bila ada yang tertinggal, tanyakan ke puskesmas tentang imunisasi kejar.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, e_worried())}<div class="bubble">Buka buku<br>imunisasinya.</div></div>'''))
A.append(page(6, f'''
<div class="lead">Aku sudah lama dikalahkan di banyak tempat, bukan oleh kecap atau kerokan, melainkan oleh vaksin.</div>
<div class="g40"></div>
<div class="title">Aku paling takut pada {hl("orang tua yang rajin membuka buku imunisasi.")}</div>
<div class="g24"></div>
<div class="lead red" style="font-weight:700">Salam, Toksin Difteri.</div>
<div class="grow"></div>
<div class="row" style="gap:20px"><div class="card" style="flex:1"><div class="lead" style="font-weight:800;font-size:40px;line-height:1.2">Simpan, kirim ke wali kelas dan orang tua, lalu follow untuk mitos berikutnya.</div>{RPP_LINE}</div>{mascot(170, e_happy())}</div>''',
'<div class="note">Ceritanya fiksi; racun tidak berbicara. Yang nyata: difteri masih ditemukan di Indonesia, bisa fatal, dan dapat dicegah dengan vaksin (DPT dan booster-nya). Tidak semua radang tenggorokan berselaput putih adalah difteri; amandel bernanah karena kuman lain jauh lebih sering. Hanya dokter yang bisa membedakannya.</div>', bottom=250))


os.makedirs(OUT, exist_ok=True)
for i, s in enumerate(A, 1): open(os.path.join(OUT, f"s{i}.html"), "w").write(s)
