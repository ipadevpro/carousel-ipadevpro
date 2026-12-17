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


def ban(cx, cy, r):
    a = 0.7071 * r
    return f'<g fill="none" stroke-linecap="round"><circle cx="{cx}" cy="{cy}" r="{r}" stroke="#1B1B1F" stroke-width="30"/><line x1="{cx-a}" y1="{cy-a}" x2="{cx+a}" y2="{cy+a}" stroke="#1B1B1F" stroke-width="30"/><circle cx="{cx}" cy="{cy}" r="{r}" stroke="#B5483A" stroke-width="20"/><line x1="{cx-a}" y1="{cy-a}" x2="{cx+a}" y2="{cy+a}" stroke="#B5483A" stroke-width="20"/></g>'

def _eyes(dy=0, brow=False):
    b = '<path d="M 205 165 L 238 177 M 305 165 L 272 177" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>' if brow else ''
    return f'<circle cx="238" cy="220" r="25" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/><circle cx="278" cy="220" r="25" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/><circle cx="243" cy="{225+dy}" r="10" fill="#1B1B1F"/><circle cx="283" cy="{225+dy}" r="10" fill="#1B1B1F"/><circle cx="246" cy="{221+dy}" r="3" fill="#FFFDF6"/><circle cx="286" cy="{221+dy}" r="3" fill="#FFFDF6"/>{b}'

def e_calm(): return _eyes() + '<path d="M 240 282 Q 258 296 276 282" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'
def e_worried(): return _eyes(2, True) + '<path d="M 240 296 Q 258 278 276 296" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'
def e_happy(): return '<path d="M 218 228 Q 238 200 258 228 M 262 228 Q 282 200 302 228" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/><path d="M 236 276 Q 258 304 282 276" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>'

# ---------- ilustrasi: Suhu Inti Tubuh / Si Tiga Puluh Tujuh (termometer) ----------
# tubuh bulat jingga dengan skala suhu melengkung di atas dan uap panas
BLOB = "M 150 66 C 222 66 258 116 258 172 C 258 232 212 272 150 272 C 88 272 42 232 42 172 C 42 116 78 66 150 66 Z"
def body(eyes):
    return f'''<path d="M 96 40 C 86 28 104 20 94 6 M 150 34 C 140 22 158 14 148 0 M 204 40 C 194 28 212 20 202 6" fill="none" stroke="#B5483A" stroke-width="7" stroke-linecap="round"/>
<path d="{BLOB}" fill="#B5573A" transform="translate(9 9)"/>
<path d="{BLOB}" fill="#F08A5D" stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round"/>
<path d="M 86 128 C 110 96 190 96 214 128" fill="none" stroke="#FBC3A5" stroke-width="16" stroke-linecap="round"/>
<path d="M 86 128 L 96 140 M 118 108 L 122 122 M 150 101 L 150 116 M 182 108 L 178 122 M 214 128 L 204 140" fill="none" stroke="#1B1B1F" stroke-width="5" stroke-linecap="round"/>
<path d="M 72 196 C 70 170 80 150 96 138" fill="none" stroke="#FBC3A5" stroke-width="11" stroke-linecap="round"/>
<g transform="translate(-108 -36)">{eyes}</g>'''

def mascot(size, eyes, shadow="#BCCADA"):
    return f'''<svg width="{size}" height="{size}" viewBox="0 0 300 300" role="img" aria-label="Suhu Inti Tubuh">
<ellipse cx="150" cy="286" rx="104" ry="12" fill="{shadow}"/>{body(eyes)}</svg>'''

coin = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"><circle cx="138" cy="198" r="72" fill="#9A6414" stroke-width="0"/><circle cx="130" cy="190" r="72" fill="#F2B73D"/><circle cx="130" cy="190" r="48" fill="none" stroke="#C8902A" stroke-width="7"/><path d="M 82 160 C 92 140 108 130 124 128" fill="none" stroke="#FFE9A8" stroke-width="11"/></g>"""
# jaket tebal
JK = "M 100 74 Q 130 100 160 74 L 206 94 L 240 222 L 202 234 L 188 164 L 188 270 L 72 270 L 72 164 L 58 234 L 20 222 L 54 94 Z"
jamu = f"""<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"><path d="{JK}" fill="#3F5F85" stroke-width="0" transform="translate(9 9)"/><path d="{JK}" fill="#6A8FB8"/><path d="M 130 96 L 130 270" fill="none"/><path d="M 100 74 Q 130 112 160 74" fill="#4E719A"/><path d="M 76 120 C 80 108 88 100 98 96" fill="none" stroke="#A9C3DE" stroke-width="10"/><path d="M 72 236 L 188 236" fill="none" stroke-width="6"/></g>"""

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

def ban_pair(w=790, h=350, shadow="#BCCADA"):
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 790 350" role="img" aria-label="Koin kerokan dan jaket tebal dicoret">
<ellipse cx="260" cy="330" rx="110" ry="12" fill="{shadow}"/><ellipse cx="525" cy="330" rx="110" ry="12" fill="{shadow}"/>
<g transform="translate(130 0)">{coin}</g><g transform="translate(395 0)">{jamu}</g>{ban(260,190,110)}{ban(525,190,110)}</svg>'''

SOFT_SELLING = False   # Jumat: jalur A pagi tanpa soft selling
RPP_LINE = ''

# ===== Suhu Inti Tubuh / Si Tiga Puluh Tujuh (thread Threads 16 Des 2026, kelelahan panas) =====
A = []
A.append(page(1, f'''
<div class="title">Anak yang {hl("pusing, mual, dan lemas")} setelah main bola di bawah terik bukan sedang masuk angin.</div>
<div class="g40"></div>
<div class="lead red" style="font-weight:700">Jangan dikerok lalu diselimuti jaket tebal supaya “anginnya keluar”.</div>
<div class="grow"></div>
<div style="display:flex;justify-content:center">{ban_pair(840,372)}</div>
<div class="grow" style="max-height:60px"></div>''', SWIPE_A))
A.append(page(2, f'''
<div class="label">Namaku Suhu Inti Tubuh.<br>Julukanku Si Tiga Puluh Tujuh.</div>
<div class="g24"></div>
<div class="display" style="font-size:84px">Kamu mengira ini masuk angin.</div>
<div class="g24"></div>
<div class="title">{hl("Aku sedang merangkak naik.")}</div>
<div class="g40"></div>
<div class="text">Aku panas di bagian dalam tubuh: otak, jantung, organ perut. Aku suka bertahan di sekitar 37°C. Kalau terlalu panas, aku membuang panas lewat keringat dan pembuluh darah kulit yang melebar.</div>
<div class="grow"></div>
<div class="row">{mascot(240, e_worried())}<div class="small" style="max-width:440px">Dua jam main bola tanpa topi, botol minumnya kosong sejak awal.</div></div>'''))
A.append(page(3, f'''
<div class="display" style="font-size:84px">Kenapa jaket dan kerokan {hl("keliru?")}</div>
<div class="g56"></div>
<div class="item"><div class="label">Pintu keluarku dikunci</div><div class="text">Keringatnya hampir habis karena kurang minum. Kulitnya ditutup jaket. Panas tidak punya jalan keluar.</div></div>
<div class="g32"></div><div class="rule"></div><div class="g32"></div>
<div class="item"><div class="label">Kerokan tidak membuang panas</div><div class="text">Kulit makin merah, tetapi suhuku tidak turun satu derajat pun. Kalau terus naik, kelelahan panas bisa menjadi sengatan panas: bingung, bicara kacau, pingsan, atau kejang.</div></div>
<div class="grow" style="min-height:48px"></div>
<div class="lead red" style="font-weight:700">Aku butuh jalan keluar, bukan pintu yang dikunci.</div>'''))
A.append(page(4, f'''
<div class="display">Wahai {hl("guru:")}</div>
<div class="g56"></div>
<div class="steps" style="gap:40px">
<div class="step"><div class="num">1</div><div class="text"><b>Saat olahraga atau upacara di terik,</b> sediakan waktu minum dan tempat teduh.</div></div>
<div class="step"><div class="num">2</div><div class="text"><b>Murid pusing dan mual setelah <span class="nw">panas-panasan:</span></b> pindahkan ke tempat teduh, longgarkan baju, beri minum bila ia sadar.</div></div>
<div class="step"><div class="num">3</div><div class="text"><b>Murid bingung, pingsan, atau kejang:</b> segera hubungi layanan darurat dan orang tua.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, e_calm())}<div class="bubble">Teduh dulu,<br>bukan kerok dulu.</div></div>'''))
A.append(page(5, f'''
<div class="display" style="font-size:88px">Untuk {hl("Ayah dan Bunda:")}</div>
<div class="g56"></div>
<div class="steps" style="gap:36px">
<div class="bul"><div class="dot"></div><div class="text">Bawakan botol minum dan topi saat anak bermain di luar siang hari.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Pusing, mual, lemas setelah kepanasan: bawa ke tempat teduh, buka pakaian berlebih, kipasi, basahi kulit, beri minum sedikit-sedikit.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Ke IGD bila anak bingung, sulit dibangunkan, kejang, muntah terus, atau tidak membaik dalam 30 sampai 60 menit.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, e_worried())}<div class="bubble">Bukakan<br>jendelanya.</div></div>'''))
A.append(page(6, f'''
<div class="lead">Aku tidak membenci matahari. Aku hanya butuh bantuan saat matahari terlalu kuat dan air terlalu sedikit.</div>
<div class="g40"></div>
<div class="title">Jangan kurung aku dengan jaket. {hl("Bukakan jendelanya.")}</div>
<div class="g24"></div>
<div class="text">Aku akan turun sendiri ke 37.</div>
<div class="g24"></div>
<div class="lead red" style="font-weight:700">Salam, Suhu Inti Tubuh.</div>
<div class="grow"></div>
<div class="row" style="gap:20px"><div class="card" style="flex:1"><div class="lead" style="font-weight:800;font-size:40px;line-height:1.2">Simpan, kirim ke guru olahraga dan orang tua, lalu follow untuk mitos berikutnya.</div>{RPP_LINE}</div>{mascot(170, e_happy())}</div>''',
'<div class="note">Ceritanya fiksi; suhu tubuh tidak bisa bicara. Yang nyata: kelelahan panas dan sengatan panas bisa terjadi pada anak yang beraktivitas di terik dan kurang minum, dan pendinginan adalah pertolongan pertama yang dianjurkan. Kerokan tidak menurunkan suhu inti. Pusing dan mual juga bisa disebabkan hal lain, jadi periksakan bila ragu.</div>', bottom=250))


os.makedirs(OUT, exist_ok=True)
for i, s in enumerate(A, 1): open(os.path.join(OUT, f"s{i}.html"), "w").write(s)
