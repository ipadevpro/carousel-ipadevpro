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

# ---------- ilustrasi: Merkaptan / Si Bau Penjaga (awan bau) ----------
CLOUD = "M 60 200 Q 22 196 30 156 Q 36 120 76 124 Q 80 74 132 72 Q 172 52 204 88 Q 254 82 262 132 Q 292 150 274 190 Q 262 222 222 214 Q 190 240 150 226 Q 106 244 82 216 Q 64 214 60 200 Z"
def body(eyes):
    # awan bau kuning kehijauan: flat 3 nada, outline tinta 7px, bayangan datar
    return f'''<path d="{CLOUD}" fill="#A9B45C" transform="translate(9 9)"/>
<path d="{CLOUD}" fill="#DDE39A" stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round"/>
<path d="M 70 196 Q 110 214 150 204 Q 196 220 236 198" fill="none" stroke="#C3CB72" stroke-width="14" stroke-linecap="round"/>
<path d="M 96 108 Q 116 88 146 90" fill="none" stroke="#F4F6D2" stroke-width="12" stroke-linecap="round"/>
<path d="M 40 252 Q 52 238 40 226 M 264 250 Q 276 236 264 224" fill="none" stroke="#A9B45C" stroke-width="7" stroke-linecap="round"/>
<g transform="translate(-102 -66)">{eyes}</g>'''

def mascot(size, eyes, shadow="#BCCADA"):
    return f'''<svg width="{size}" height="{size}" viewBox="0 0 300 300" role="img" aria-label="Merkaptan">
<ellipse cx="150" cy="282" rx="110" ry="12" fill="{shadow}"/>{body(eyes)}</svg>'''

switch_icon = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">
<rect x="62" y="48" width="140" height="200" rx="22" fill="#C9C2B0" stroke-width="0" transform="translate(9 9)"/>
<rect x="62" y="48" width="140" height="200" rx="22" fill="#F4EFE2"/>
<rect x="104" y="96" width="56" height="104" rx="12" fill="#FFFDF6"/>
<path d="M 108 150 L 156 150 L 156 196 L 108 196 Z" fill="#D9D2C0" stroke-width="5"/>
<circle cx="132" cy="70" r="6" fill="#8E8778" stroke-width="0"/><circle cx="132" cy="226" r="6" fill="#8E8778" stroke-width="0"/>
</g>"""
lighter_icon = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">
<path d="M 40 210 L 150 150 L 168 182 L 58 242 Z" fill="#C0392B"/>
<path d="M 150 150 L 214 116 L 222 130 L 168 182 Z" fill="#B8BEC6"/>
<path d="M 84 214 L 120 194" fill="none" stroke="#E57364" stroke-width="8"/>
<path d="M 236 112 Q 258 82 238 52 Q 234 80 220 92 Q 212 106 236 112 Z" fill="#F2B73D"/>
<path d="M 234 104 Q 244 88 236 74 Q 230 92 234 104 Z" fill="#FFE9A8" stroke-width="0"/>
</g>"""

def ban_pair(w=790, h=350, shadow="#BCCADA"):
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 790 350" role="img" aria-label="Saklar lampu dan korek kompor dicoret">
<ellipse cx="260" cy="330" rx="110" ry="12" fill="{shadow}"/><ellipse cx="525" cy="330" rx="110" ry="12" fill="{shadow}"/>
<g transform="translate(128 40)">{switch_icon}</g><g transform="translate(395 40)">{lighter_icon}</g>{ban(260,190,110)}{ban(525,190,110)}</svg>'''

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
SOFT_SELLING = False   # Rabu 16 Des 2026 (WIB, tanggal tayang): hari jalur C, tanpa promosi di jalur A
RPP_LINE = ''

# ===== Merkaptan / Si Bau Penjaga (thread Threads 15 Des 2026) =====
A = []
A.append(page(1, f'''
<div class="title" style="font-size:72px">Tercium bau gas elpiji di dapur? {hl("Jangan sentuh saklar lampu.")}</div>
<div class="g40"></div>
<div class="lead red" style="font-weight:700">Jangan nyalakan kipas angin. Jangan coba nyalakan kompor “sekali lagi” untuk memastikan.</div>
<div class="g40"></div>
<div class="small">Bau itu bukan bau sampah. Itu alarm.</div>
<div class="grow"></div>
<div style="display:flex;justify-content:center">{ban_pair(880,390)}</div>''', SWIPE_A))
A.append(page(2, f'''
<div class="label">Namaku Merkaptan.<br>Julukanku Si Bau Penjaga.</div>
<div class="g24"></div>
<div class="display" style="font-size:84px">Kamu mengira aku bau sampah.</div>
<div class="g24"></div>
<div class="title">{hl("Aku alarmnya.")}</div>
<div class="g40"></div>
<div class="text">Gas elpiji aslinya hampir tidak berbau. Aku sengaja dicampurkan dalam jumlah sangat sedikit supaya hidung manusia tahu ada gas yang bocor.</div>
<div class="grow"></div>
<div class="row">{mascot(240, e_worried())}<div class="small" style="max-width:440px">Bau “telur busuk” atau “kol basi” yang kamu cium itu aku. Aku bukan gasnya.</div></div>'''))
A.append(page(3, f'''
<div class="display" style="font-size:84px">Kenapa saklar dan korek {hl("berbahaya?")}</div>
<div class="g56"></div>
<div class="item"><div class="label">Percikan kecil sudah cukup</div><div class="text">Saklar yang ditekan bisa memercikkan bunga api kecil. Korek kompor jelas memercikkan api. Bila gasnya sudah cukup banyak, percikan itu bisa menyulut api atau ledakan.</div></div>
<div class="g32"></div><div class="rule"></div><div class="g32"></div>
<div class="item"><div class="label">Gasnya mengendap di bawah</div><div class="text">Gas elpiji lebih berat dari udara. Ia mengendap di lantai dan menumpuk di sudut dapur yang tertutup.</div></div>
<div class="grow" style="min-height:48px"></div>
<div class="lead red" style="font-weight:700">Seperti menyalakan korek di ruangan penuh serbuk mesiu yang tak terlihat.</div>'''))
A.append(page(4, f'''
<div class="display">Wahai {hl("guru:")}</div>
<div class="g56"></div>
<div class="steps" style="gap:40px">
<div class="step"><div class="num">1</div><div class="text"><b>Ajarkan murid</b> bahwa bau gas adalah alarm, bukan bau sampah. Latih kalimat “Bau gas, jangan sentuh saklar.”</div></div>
<div class="step"><div class="num">2</div><div class="text"><b>Di lab,</b> periksa selang dan regulator pembakar sebelum praktikum.</div></div>
<div class="step"><div class="num">3</div><div class="text"><b>Masukkan langkah aman saat bau gas</b> ke simulasi kebencanaan sekolah, bukan hanya gempa dan kebakaran.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, e_calm())}<div class="bubble">Bau gas,<br>jangan sentuh saklar.</div></div>'''))
A.append(page(5, f'''
<div class="display" style="font-size:88px">Untuk {hl("Ayah dan Bunda:")}</div>
<div class="g56"></div>
<div class="steps" style="gap:36px">
<div class="bul"><div class="dot"></div><div class="text">Jangan sentuh saklar, kipas, atau colokan. Buka pintu dan jendela, lepas regulator, bawa tabung ke luar bila aman.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Telepon dari luar rumah. Bila bau tetap kuat atau ada api, hubungi pemadam kebakaran (113) atau 112.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Ganti selang yang retak dan pakai regulator bertanda SNI.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, e_worried())}<div class="bubble">Buka jendela,<br>bukan saklar.</div></div>'''))
A.append(page(6, f'''
<div class="lead">Aku tidak bisa memadamkan api. Aku hanya bisa memberi tahu.</div>
<div class="g40"></div>
<div class="title">Kalau anakmu berkata “dapurnya bau aneh”, {hl("percayalah pada hidungnya.")}</div>
<div class="g24"></div>
<div class="lead red" style="font-weight:700">Salam, Merkaptan.</div>
<div class="grow"></div>
<div class="row" style="gap:20px"><div class="card" style="flex:1"><div class="lead" style="font-weight:800;font-size:40px;line-height:1.2">Simpan, kirim ke guru dan orang tua, lalu follow untuk mitos berikutnya.</div>{RPP_LINE}</div>{mascot(170, e_happy())}</div>''',
'<div class="note">Ceritanya fiksi; merkaptan tentu tidak berbicara. Yang nyata: elpiji diberi pembau agar kebocoran tercium, dan percikan listrik atau api dapat menyulut gas yang bocor. Keterbatasan: tidak setiap kebocoran berujung ledakan, tergantung kadar gas dan ventilasi. Bila ragu, keluar dulu dan minta bantuan petugas.</div>', bottom=250))


os.makedirs(OUT, exist_ok=True)
for i, s in enumerate(A, 1): open(os.path.join(OUT, f"s{i}.html"), "w").write(s)
