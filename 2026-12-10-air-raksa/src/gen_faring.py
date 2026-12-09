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

# ---------- ilustrasi: Merkuri / Si Perak Cair ----------
BLOB = "M 42 178 Q 34 78 150 70 Q 266 78 258 178 Q 256 240 150 242 Q 44 240 42 178 Z"
def body(eyes):
    # butiran raksa: flat 3 nada perak, outline tinta 7px, bayangan datar
    return f'''<path d="{BLOB}" fill="#8E99A6" transform="translate(9 9)"/>
<path d="{BLOB}" fill="#D3D9E0" stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round"/>
<path d="M 62 186 Q 66 226 150 230 Q 232 226 240 186" fill="none" stroke="#A9B3BE" stroke-width="16" stroke-linecap="round"/>
<path d="M 72 140 Q 82 100 120 90" fill="none" stroke="#FFFFFF" stroke-width="14" stroke-linecap="round"/>
<circle cx="268" cy="232" r="13" fill="#D3D9E0" stroke="#1B1B1F" stroke-width="5"/>
<circle cx="30" cy="236" r="9" fill="#D3D9E0" stroke="#1B1B1F" stroke-width="5"/>
<g transform="translate(-108 -70)">{eyes}</g>'''

def mascot(size, eyes, shadow="#BCCADA"):
    return f'''<svg width="{size}" height="{size}" viewBox="0 0 300 300" role="img" aria-label="Merkuri">
<ellipse cx="150" cy="282" rx="110" ry="12" fill="{shadow}"/>{body(eyes)}</svg>'''

broom_icon = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">
<line x1="196" y1="24" x2="128" y2="150" stroke="#9C6B3C" stroke-width="16"/>
<line x1="196" y1="24" x2="128" y2="150" fill="none" stroke-width="0"/>
<path d="M 104 136 L 158 164 L 150 250 Q 96 262 52 232 Z" fill="#F2B73D"/>
<path d="M 82 200 L 66 236 M 108 208 L 98 246 M 132 214 L 128 250" fill="none" stroke="#C98A14" stroke-width="6"/>
</g>"""
vacuum_icon = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">
<path d="M 160 150 Q 214 120 210 60 L 210 34" fill="none" stroke="#1B1B1F" stroke-width="12"/>
<rect x="190" y="22" width="40" height="22" rx="8" fill="#5E594E"/>
<rect x="40" y="130" width="150" height="100" rx="40" fill="#8EC6E6"/>
<path d="M 66 156 Q 90 146 116 150" fill="none" stroke="#D4EDFA" stroke-width="10"/>
<circle cx="74" cy="236" r="18" fill="#5E594E"/><circle cx="160" cy="236" r="18" fill="#5E594E"/>
</g>"""

def ban_pair(w=790, h=350, shadow="#BCCADA"):
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 790 350" role="img" aria-label="Sapu dan vacuum dicoret">
<ellipse cx="260" cy="330" rx="110" ry="12" fill="{shadow}"/><ellipse cx="525" cy="330" rx="110" ry="12" fill="{shadow}"/>
<g transform="translate(140 30)">{broom_icon}</g><g transform="translate(400 30)">{vacuum_icon}</g>{ban(260,190,110)}{ban(525,190,110)}</svg>'''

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

SOFT_SELLING = True   # Kamis 10 Des 2026 (WIB, tanggal tayang)
RPP_LINE = '<div class="g16"></div><div class="rpp">Mengajar suhu dan kalor? <b>Komentar RPP</b>, saya kirim link preview gratis generator LKPD praktikum & soal HOTS buatan saya lewat DM.</div>' if SOFT_SELLING else ''

# ===== Merkuri / Si Perak Cair (thread Threads 9 Des 2026) =====
A = []
A.append(page(1, f'''
<div class="title" style="font-size:72px">Termometer raksa pecah di lantai? {hl("Jangan disapu.")}</div>
<div class="g40"></div>
<div class="lead red" style="font-weight:700">Jangan juga disedot vacuum atau dibuang ke wastafel. Yang berbahaya justru bagian yang tidak terlihat.</div>
<div class="g40"></div>
<div class="small">Satu termometer berisi sedikit merkuri. Risikonya rendah bila dibersihkan dengan cara yang benar.</div>
<div class="grow"></div>
<div style="display:flex;justify-content:center">{ban_pair(880,390)}</div>''', SWIPE_A))
A.append(page(2, f'''
<div class="label">Namaku Merkuri.<br>Julukanku Si Perak Cair.</div>
<div class="g24"></div>
<div class="display" style="font-size:84px">Kamu mengira aku cuma butiran.</div>
<div class="g24"></div>
<div class="title">{hl("Aku bisa berubah jadi uap.")}</div>
<div class="g40"></div>
<div class="text">Aku satu-satunya logam yang cair di suhu kamar. Banyak rumah masih menyimpanku di termometer kaca lama di laci obat.</div>
<div class="grow"></div>
<div class="row">{mascot(240, e_worried())}<div class="small" style="max-width:440px">Bentuk perakku tidak terlalu berbahaya kalau tidak disentuh. Uapku tidak berwarna dan tidak berbau.</div></div>'''))
A.append(page(3, f'''
<div class="display" style="font-size:84px">Kenapa sapu dan vacuum itu {hl("keliru?")}</div>
<div class="g56"></div>
<div class="item"><div class="label">Sapu memecahku jadi butiran kecil</div><div class="text">Butiranku terlempar ke celah ubin, lalu menguap pelan-pelan berbulan-bulan di ruangan tempat anak bermain di lantai.</div></div>
<div class="g32"></div><div class="rule"></div><div class="g32"></div>
<div class="item"><div class="label">Vacuum membuatku menguap lebih cepat</div><div class="text">Mesinnya hangat dan berembus, jadi uapku menyebar ke seluruh ruangan. Dibuang ke wastafel, aku mengendap di pipa lalu sampai ke air dan ikan.</div></div>
<div class="grow" style="min-height:48px"></div>
<div class="lead red" style="font-weight:700">Seperti sirup tumpah yang disapu kemoceng: kini menempel di mana-mana.</div>'''))
A.append(page(4, f'''
<div class="display">Wahai {hl("guru:")}</div>
<div class="g56"></div>
<div class="steps" style="gap:36px">
<div class="step"><div class="num">1</div><div class="text"><b>Bila termometer raksa pecah di lab:</b> keluarkan murid, buka jendela, matikan kipas yang mengarah ke tumpahan.</div></div>
<div class="step"><div class="num">2</div><div class="text"><b>Jangan izinkan murid</b> menyentuh atau “bermain” dengan butirannya.</div></div>
<div class="step"><div class="num">3</div><div class="text"><b>Simpan toples berisi merkuri</b> sebagai limbah B3, bukan sampah biasa.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, e_calm())}<div class="bubble">Buka jendela dulu,<br>baru bersihkan.</div></div>'''))
A.append(page(5, f'''
<div class="display" style="font-size:88px">Untuk {hl("Ayah dan Bunda:")}</div>
<div class="g56"></div>
<div class="steps" style="gap:36px">
<div class="bul"><div class="dot"></div><div class="text">Pakai sarung tangan. Dorong butiran dengan dua potong karton, ambil yang kecil dengan selotip.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Masukkan ke toples bertutup rapat, beri label, serahkan ke pengelola limbah B3 atau puskesmas setempat.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Bila tumpahannya banyak, ada yang tertelan, atau anak mengeluh sesak, segera hubungi tenaga kesehatan.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, e_worried())}<div class="bubble">Karton dan selotip,<br>bukan sapu.</div></div>'''))
S6 = 'style="font-size:36px"' if SOFT_SELLING else ''
T6 = 'style="font-size:54px"' if SOFT_SELLING else ''
A.append(page(6, f'''
<div class="lead" {S6}>Aku tidak jahat. Aku hanya logam yang terlalu mudah berubah menjadi udara. Jangan dikejar, jangan disebar. Tangkap aku dengan karton, lalu kurung aku di toples.</div>
<div class="g40"></div>
<div class="title" {T6}>Yang perlu dilakukan bukan menyapu cepat. {hl("Buka jendela, lalu bersihkan pelan.")}</div>
<div class="g24"></div>
<div class="lead red" style="font-weight:700">Salam, Merkuri.</div>
<div class="grow"></div>
<div class="row" style="gap:20px"><div class="card" style="flex:1"><div class="lead" style="font-weight:800;font-size:40px;line-height:1.2">Simpan, kirim ke guru yang punya lab, lalu follow untuk mitos berikutnya.</div>{RPP_LINE}</div>{mascot(170, e_happy())}</div>''',
'<div class="note">Ceritanya fiksi. Yang nyata: merkuri cair menguap di suhu kamar, menyapu dan vacuum menyebarkannya, dan uapnya lebih berbahaya daripada sentuhan singkat. Satu termometer berisi sedikit merkuri, jadi risikonya rendah bila dibersihkan dengan benar.</div>', bottom=250))


os.makedirs(OUT, exist_ok=True)
for i, s in enumerate(A, 1): open(os.path.join(OUT, f"s{i}.html"), "w").write(s)
