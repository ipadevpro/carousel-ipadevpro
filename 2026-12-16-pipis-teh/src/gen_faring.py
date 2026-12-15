"""Jalur A · personifikasi + maskot · sistem desain v2 (Impeccable, 14 Nov 2026).
Pakai: salin file ini ke <folder>/src/, ganti isi daftar A (6 slide) dan maskot/ilustrasi bila tokohnya lain, lalu
  python3 gen_faring.py <outdir>     -> s1.html..s6.html
  node template/render_html.js <outdir> <outdir>   -> slide1..6.jpg (1080x1350)
Aturan sistem ada di PIPELINE.md bagian "Sistem desain v2".
Contoh lengkap: Leptin (2026-11-14). Maskot: flat 3 nada, outline tinta 7px, bayangan datar #BCCADA.
SOFT SELLING RPP (Selasa/Kamis/Sabtu): taruh RPP_LINE di bawah kartu CTA slide 6 (lihat contoh di bawah, tinggal aktifkan).
"""
import os, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))

INK = "#1B1B1F"; GREY = "#5E594E"; RED = "#B5483A"; PAPER = "#FBF3DF"; CARD = "#FFFDF6"; HLC = "#FFE14D"

def ban(cx, cy, r):
    a = 0.7071 * r
    return f'<g fill="none" stroke-linecap="round"><circle cx="{cx}" cy="{cy}" r="{r}" stroke="#1B1B1F" stroke-width="30"/><line x1="{cx-a}" y1="{cy-a}" x2="{cx+a}" y2="{cy+a}" stroke="#1B1B1F" stroke-width="30"/><circle cx="{cx}" cy="{cy}" r="{r}" stroke="#B5483A" stroke-width="20"/><line x1="{cx-a}" y1="{cy-a}" x2="{cx+a}" y2="{cy+a}" stroke="#B5483A" stroke-width="20"/></g>'

def _eyes(dy=0, brow=False):
    b = '<path d="M 205 165 L 238 177 M 305 165 L 272 177" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>' if brow else ''
    return f'<circle cx="238" cy="220" r="25" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/><circle cx="278" cy="220" r="25" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/><circle cx="243" cy="{225+dy}" r="10" fill="#1B1B1F"/><circle cx="283" cy="{225+dy}" r="10" fill="#1B1B1F"/><circle cx="246" cy="{221+dy}" r="3" fill="#FFFDF6"/><circle cx="286" cy="{221+dy}" r="3" fill="#FFFDF6"/>{b}'
def e_calm(): return _eyes() + '<path d="M 240 282 Q 258 296 276 282" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'
def e_worried(): return _eyes(2, True) + '<path d="M 240 296 Q 258 278 276 296" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'
def e_happy(): return '<path d="M 218 228 Q 238 200 258 228 M 262 228 Q 282 200 302 228" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/><path d="M 236 276 Q 258 304 282 276" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>'

# ---------- ilustrasi: Glomerulus / Si Saringan Mungil (ginjal kecil berisi gulungan pembuluh) ----------
BEAN = "M 150 60 Q 250 50 262 140 Q 272 232 186 244 Q 144 248 140 214 Q 136 186 112 196 Q 52 222 40 160 Q 30 84 150 60 Z"
def body(eyes):
    # ginjal merah bata muda: flat 3 nada, outline tinta 7px, bayangan datar
    return f'''<path d="{BEAN}" fill="#B9645A" transform="translate(9 9)"/>
<path d="{BEAN}" fill="#E8998C" stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round"/>
<path d="M 58 176 Q 72 212 108 204 M 168 236 Q 230 236 248 180" fill="none" stroke="#D07C70" stroke-width="13" stroke-linecap="round"/>
<path d="M 76 104 Q 100 76 140 72" fill="none" stroke="#F8CFC6" stroke-width="12" stroke-linecap="round"/>
<path d="M 196 200 q 10 -14 20 0 q 10 14 20 0" fill="none" stroke="#B5483A" stroke-width="6" stroke-linecap="round"/>
<g transform="translate(-104 -78)">{eyes}</g>'''

def mascot(size, eyes, shadow="#BCCADA"):
    return f'''<svg width="{size}" height="{size}" viewBox="0 0 300 300" role="img" aria-label="Glomerulus">
<ellipse cx="150" cy="282" rx="110" ry="12" fill="{shadow}"/>{body(eyes)}</svg>'''

jamu_icon = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">
<path d="M 70 70 L 194 70 L 178 250 L 86 250 Z" fill="#B88A2E" stroke-width="0" transform="translate(9 9)"/>
<path d="M 70 70 L 194 70 L 178 250 L 86 250 Z" fill="#F4EFE2"/>
<path d="M 76 120 L 188 120 L 178 250 L 86 250 Z" fill="#E0A63A"/>
<path d="M 96 140 L 102 224" fill="none" stroke="#F2C76A" stroke-width="9"/>
<path d="M 160 40 Q 176 70 166 104" fill="none" stroke="#9C6B3C" stroke-width="9"/>
</g>"""
galon_icon = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">
<path d="M 60 96 Q 60 74 86 72 L 176 72 Q 202 74 202 96 L 202 236 Q 202 256 180 256 L 82 256 Q 60 256 60 236 Z" fill="#6FA6CE" stroke-width="0" transform="translate(9 9)"/>
<rect x="110" y="30" width="42" height="26" rx="6" fill="#4C7FB0"/>
<path d="M 116 56 L 146 56 L 152 72 L 110 72 Z" fill="#BFDDF2"/>
<path d="M 60 96 Q 60 74 86 72 L 176 72 Q 202 74 202 96 L 202 236 Q 202 256 180 256 L 82 256 Q 60 256 60 236 Z" fill="#BFDDF2"/>
<path d="M 60 140 L 202 140 M 60 196 L 202 196" fill="none" stroke="#8EBFE2" stroke-width="7"/>
<path d="M 82 100 L 82 230" fill="none" stroke="#E6F3FB" stroke-width="10"/>
</g>"""

def ban_pair(w=790, h=350, shadow="#BCCADA"):
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 790 350" role="img" aria-label="Gelas jamu dan galon air dicoret">
<ellipse cx="260" cy="330" rx="110" ry="12" fill="{shadow}"/><ellipse cx="525" cy="330" rx="110" ry="12" fill="{shadow}"/>
<g transform="translate(128 30)">{jamu_icon}</g><g transform="translate(394 30)">{galon_icon}</g>{ban(260,190,110)}{ban(525,190,110)}</svg>'''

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
SOFT_SELLING = False   # jalur A2 selalu tanpa promosi
RPP_LINE = ''

# ===== Glomerulus / Si Saringan Mungil (thread Threads 11 Des 2026) =====
A = []
A.append(page(1, f'''
<div class="title" style="font-size:64px">Anak yang pipisnya seperti teh dan wajahnya sembap, beberapa minggu setelah radang tenggorokan, {hl("bukan karena kurang minum.")}</div>
<div class="g40"></div>
<div class="lead red" style="font-weight:700">Jangan diberi jamu peluruh kencing atau dipaksa minum bergalon-galon.</div>
<div class="g32"></div>
<div class="small">Bisa jadi saringan kecil di ginjalnya sedang meradang.</div>
<div class="grow"></div>
<div style="display:flex;justify-content:center">{ban_pair(760,337)}</div>''', SWIPE_A))
A.append(page(2, f'''
<div class="label">Namaku Glomerulus.<br>Julukanku Si Saringan Mungil.</div>
<div class="g24"></div>
<div class="display" style="font-size:80px">Kamu mengira ini kurang minum.</div>
<div class="g24"></div>
<div class="title">{hl("Aku sedang meradang.")}</div>
<div class="g40"></div>
<div class="text">Aku gulungan pembuluh darah kecil di dalam ginjal. Tugasku menyaring darah: membuang sisa dan air berlebih menjadi urine, sambil menahan sel darah dan protein tetap di dalam tubuh.</div>
<div class="grow"></div>
<div class="row">{mascot(230, e_worried())}<div class="small" style="max-width:440px">Ada sekitar sejuta diriku di setiap ginjal.</div></div>'''))
A.append(page(3, f'''
<div class="display" style="font-size:80px">Kenapa minum banyak {hl("keliru?")}</div>
<div class="g48" style="height:48px"></div>
<div class="item"><div class="label">Saringanku bocor dan tersumbat</div><div class="text">Saat tubuh melawan kuman radang tenggorokan, gumpalan antibodi tersangkut padaku. Sel darah merah lolos dan membuat urine berwarna teh. Air dan garam tertahan, wajahnya sembap.</div></div>
<div class="g32"></div><div class="rule"></div><div class="g32"></div>
<div class="item"><div class="label">Cairan bisa makin menumpuk</div><div class="text">Aku sedang tidak sanggup membuang air. Tekanan darah bisa naik dan bengkaknya bertambah. Jamu peluruh kencing pun belum tentu aman.</div></div>
<div class="grow" style="min-height:40px"></div>
<div class="lead red" style="font-weight:700">Seperti saringan teh tersumbat ampas: makin banyak air dituang, makin cepat meluap.</div>'''))
A.append(page(4, f'''
<div class="display">Wahai {hl("guru:")}</div>
<div class="g56"></div>
<div class="steps" style="gap:40px">
<div class="step"><div class="num">1</div><div class="text"><b>Murid yang wajahnya sembap beberapa hari</b> dan mengeluh pipis berwarna gelap: sarankan ke dokter melalui orang tua.</div></div>
<div class="step"><div class="num">2</div><div class="text"><b>Saat mengajar sistem ekskresi,</b> kaitkan warna urine dengan kesehatan ginjal.</div></div>
<div class="step"><div class="num">3</div><div class="text"><b>Murid yang sedang dalam pengobatan</b> mungkin perlu aturan minum dan izin istirahat khusus.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, e_worried())}<div class="bubble">Aku bukan<br>kurang minum.</div></div>'''))
A.append(page(5, f'''
<div class="display" style="font-size:88px">Untuk {hl("Ayah dan Bunda:")}</div>
<div class="g56"></div>
<div class="steps" style="gap:36px">
<div class="bul"><div class="dot"></div><div class="text">Pipis berwarna teh, cola, atau merah bukan sekadar kurang minum. Periksakan ke dokter.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Ke IGD bila pipis sangat sedikit, bengkak makin parah, sesak napas, sakit kepala hebat, atau kejang.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Jangan memberi jamu atau obat peluruh kencing tanpa saran dokter.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, e_calm())}<div class="bubble">Lihat warnanya,<br>lalu ke dokter.</div></div>'''))
A.append(page(6, f'''
<div class="lead">Aku bukan kekurangan air. Aku saringan kecil yang terluka setelah tubuhmu melawan kuman.</div>
<div class="g40"></div>
<div class="title" style="font-size:56px">Kebanyakan dari kami pulih dengan perawatan yang tepat. {hl("Yang kubutuhkan: mata yang awas pada warna pipis.")}</div>
<div class="g24"></div>
<div class="lead red" style="font-weight:700">Salam, Glomerulus.</div>
<div class="grow"></div>
<div class="row" style="gap:20px"><div class="card" style="flex:1"><div class="lead" style="font-weight:800;font-size:40px;line-height:1.2">Simpan, kirim ke guru dan orang tua, lalu follow untuk mitos berikutnya.</div>{RPP_LINE}</div>{mascot(170, e_happy())}</div>''',
'<div class="note">Ceritanya fiksi. Yang nyata: glomerulonefritis pascastreptokokus bisa muncul beberapa minggu setelah radang tenggorokan atau infeksi kulit, dan sebagian besar anak pulih sempurna. Keterbatasan: urine gelap juga bisa karena dehidrasi, makanan, atau obat; bedanya hanya bisa dipastikan lewat pemeriksaan urine.</div>', bottom=250))


os.makedirs(OUT, exist_ok=True)
for i, s in enumerate(A, 1): open(os.path.join(OUT, f"s{i}.html"), "w").write(s)
