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

# ---------- ilustrasi: Selaput Sendi Pinggul / Si Bantalan Licin ----------
def ban(cx, cy, r):
    a = 0.7071 * r
    return f'<g fill="none" stroke-linecap="round"><circle cx="{cx}" cy="{cy}" r="{r}" stroke="#1B1B1F" stroke-width="30"/><line x1="{cx-a}" y1="{cy-a}" x2="{cx+a}" y2="{cy+a}" stroke="#1B1B1F" stroke-width="30"/><circle cx="{cx}" cy="{cy}" r="{r}" stroke="#B5483A" stroke-width="20"/><line x1="{cx-a}" y1="{cy-a}" x2="{cx+a}" y2="{cy+a}" stroke="#B5483A" stroke-width="20"/></g>'

def _eyes(dy=0, brow=False):
    b = '<path d="M 205 165 L 238 177 M 305 165 L 272 177" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>' if brow else ''
    return f'<circle cx="238" cy="220" r="25" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/><circle cx="278" cy="220" r="25" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/><circle cx="243" cy="{225+dy}" r="10" fill="#1B1B1F"/><circle cx="283" cy="{225+dy}" r="10" fill="#1B1B1F"/><circle cx="246" cy="{221+dy}" r="3" fill="#FFFDF6"/><circle cx="286" cy="{221+dy}" r="3" fill="#FFFDF6"/>{b}'
def e_calm(): return _eyes() + '<path d="M 240 282 Q 258 296 276 282" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'
def e_worried(): return _eyes(2, True) + '<path d="M 240 296 Q 258 278 276 296" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'
def e_happy(): return '<path d="M 218 228 Q 238 200 258 228 M 262 228 Q 282 200 302 228" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/><path d="M 236 276 Q 258 304 282 276" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>'

PILLOW = "M 52 92 Q 150 58 248 92 Q 276 165 248 236 Q 150 266 52 236 Q 24 165 52 92 Z"
def body(eyes):
    # bantalan sendi merah muda, flat 3 nada, outline tinta 7px, bayangan datar
    return f'''<path d="{PILLOW}" fill="#B8606F" transform="translate(9 9)"/>
<path d="{PILLOW}" fill="#F2A0AE" stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round"/>
<path d="M 64 150 C 66 122 76 106 96 98" fill="none" stroke="#FFD6DD" stroke-width="12" stroke-linecap="round"/>
<path d="M 250 40 C 258 54 266 60 266 70 C 266 80 258 86 250 86 C 242 86 234 80 234 70 C 234 60 242 54 250 40 Z" fill="#9CD3EC" stroke="#1B1B1F" stroke-width="5" stroke-linejoin="round"/>
<g transform="translate(-108 -64)">{eyes}</g>'''

def mascot(size, eyes, shadow="#BCCADA"):
    return f'''<svg width="{size}" height="{size}" viewBox="0 0 300 300" role="img" aria-label="Selaput Sendi Pinggul">
<ellipse cx="150" cy="282" rx="100" ry="12" fill="{shadow}"/>{body(eyes)}</svg>'''

hand_icon = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">
<rect x="78" y="84" width="26" height="110" rx="13" fill="#E9B48A"/><rect x="106" y="66" width="26" height="128" rx="13" fill="#E9B48A"/>
<rect x="134" y="70" width="26" height="124" rx="13" fill="#E9B48A"/><rect x="162" y="90" width="26" height="104" rx="13" fill="#E9B48A"/>
<path d="M 78 170 L 188 170 L 188 236 Q 188 272 150 272 L 112 272 Q 70 272 64 232 L 40 176 Q 34 158 52 156 Q 64 156 72 170 Z" fill="#E9B48A"/>
<path d="M 92 200 Q 130 214 170 200" fill="none" stroke="#B9835C" stroke-width="6"/>
</g>"""
leg_icon = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">
<path d="M 92 40 L 152 40 L 150 150 L 146 226 L 196 228 Q 214 230 214 250 L 214 264 L 100 264 L 104 150 Z" fill="#E9B48A"/>
<path d="M 98 150 L 156 150" fill="none" stroke="#B9835C" stroke-width="6"/>
<path d="M 214 246 L 262 246" fill="none" stroke-width="9"/>
<path d="M 236 222 L 262 246 L 236 270" fill="none" stroke-width="9"/>
</g>"""

def ban_pair(w=790, h=350, shadow="#BCCADA"):
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 790 350" role="img" aria-label="Tangan tukang urut dan kaki yang ditarik dicoret">
<ellipse cx="260" cy="330" rx="110" ry="12" fill="{shadow}"/><ellipse cx="525" cy="330" rx="110" ry="12" fill="{shadow}"/>
<g transform="translate(140 22)">{hand_icon}</g><g transform="translate(385 22) scale(.94)">{leg_icon}</g>{ban(260,190,110)}{ban(525,190,110)}</svg>'''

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
SOFT_SELLING = False   # Rabu 9 Des 2026: tanpa soft selling
RPP_LINE = '<div class="g16"></div><div class="rpp">Guru yang waktunya habis di administrasi: <b>komentar RPP</b>, saya kirim link preview gratis lewat DM.</div>' if SOFT_SELLING else ''

# ===== Selaput Sendi Pinggul / Si Bantalan Licin (thread Threads 8 Des 2026) =====
A = []
A.append(page(1, f'''
<div class="title" style="font-size:72px">Anak yang <span class="nw">tiba-tiba</span> pincang setelah pilek {hl("bukan anak yang manja.")}</div>
<div class="g40"></div>
<div class="lead red" style="font-weight:700">Dan kakinya jangan langsung dibawa ke tukang urut untuk ditarik-tarik.</div>
<div class="grow"></div>
<div style="display:flex;justify-content:center">{ban_pair(760,337)}</div>''', SWIPE_A))
A.append(page(2, f'''
<div class="label">Namaku Selaput Sendi Pinggul.<br>Julukanku Si Bantalan Licin.</div>
<div class="g24"></div>
<div class="display" style="font-size:84px">Kamu mengira dia pura-pura.</div>
<div class="g24"></div>
<div class="title">{hl("Aku sedang bengkak.")}</div>
<div class="g40"></div>
<div class="text">Aku lapisan tipis di dalam sendi pinggul yang membuat cairan pelumas. Setelah virus pilek pergi, sistem imun kadang masih “ramai” dan membuatku bengkak berisi cairan berlebih.</div>
<div class="grow"></div>
<div class="row">{mascot(240, e_worried())}<div class="small" style="max-width:440px">Sendi terasa penuh dan nyeri, jadi anak menghindari menapak. Tidak ada urat yang salah letak.</div></div>'''))
A.append(page(3, f'''
<div class="display" style="font-size:84px">Kenapa <span class="nw">ditarik-tarik</span> itu {hl("keliru?")}</div>
<div class="g56"></div>
<div class="item"><div class="label">Sendi yang meradang bisa makin nyeri</div><div class="text">Kalau ditarik dan diurut keras, nyerinya bisa bertambah. Yang bermasalah bukan urat yang pindah, tetapi selaput yang sedang bengkak.</div></div>
<div class="g32"></div><div class="rule"></div><div class="g32"></div>
<div class="item"><div class="label">Pincang mendadak bisa juga karena infeksi</div><div class="text">Infeksi bakteri di sendi juga bisa membuat anak pincang mendadak, dan itu perlu ditangani dokter secepatnya. Hanya pemeriksaan yang bisa membedakannya.</div></div>
<div class="grow" style="min-height:48px"></div>
<div class="lead red" style="font-weight:700">Seperti lampu peringatan di dasbor: periksa dulu penyebabnya.</div>'''))
A.append(page(4, f'''
<div class="display">Wahai {hl("guru:")}</div>
<div class="g56"></div>
<div class="steps">
<div class="step"><div class="num">1</div><div class="text"><b>Jangan langsung menganggap</b> murid yang tiba-tiba pincang sedang mencari alasan tidak ikut olahraga.</div></div>
<div class="step"><div class="num">2</div><div class="text"><b>Kabari orang tua</b> di hari yang sama, terutama bila anak demam atau tidak mau menapak.</div></div>
<div class="step"><div class="num">3</div><div class="text"><b>Di materi sistem gerak,</b> jelaskan bahwa sendi punya selaput dan cairan pelumas, bukan sekadar “urat”.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, e_calm())}<div class="bubble">Aku bengkak,<br>bukan pura-pura.</div></div>'''))
A.append(page(5, f'''
<div class="display" style="font-size:88px">Untuk {hl("Ayah dan Bunda:")}</div>
<div class="g56"></div>
<div class="steps" style="gap:36px">
<div class="bul"><div class="dot"></div><div class="text">Bawa ke dokter bila anak pincang mendadak, apalagi setelah sakit.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Segera ke IGD bila disertai demam, anak tampak sangat sakit, tidak bisa menapak sama sekali, atau sendi merah dan bengkak.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Hindari mengurut atau menarik kaki yang nyeri sebelum diperiksa.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, e_worried())}<div class="bubble">Periksa dulu,<br>jangan ditarik.</div></div>'''))
S6 = 'style="font-size:36px"' if SOFT_SELLING else ''
T6 = 'style="font-size:54px"' if SOFT_SELLING else ''
A.append(page(6, f'''
<div class="lead" {S6}>Aku hanya bantalan yang sedang bengkak setelah ikut berjaga melawan virus. Beri aku istirahat beberapa hari, dan biarkan dokter memastikan aku tidak sedang terinfeksi.</div>
<div class="g40"></div>
<div class="title" {T6}>Yang dia butuhkan bukan ditarik-tarik. {hl("Dia butuh diperiksa dulu.")}</div>
<div class="g24"></div>
<div class="lead red" style="font-weight:700">Salam, Selaput Sendi Pinggul.</div>
<div class="grow"></div>
<div class="row" style="gap:20px"><div class="card" style="flex:1"><div class="lead" style="font-weight:800;font-size:40px;line-height:1.2">Simpan, kirim, lalu follow untuk mitos berikutnya.</div>{RPP_LINE}</div>{mascot(170, e_happy())}</div>''',
'<div class="note">Ceritanya fiksi. Yang nyata: sinovitis transien (radang sementara selaput sendi pinggul) adalah penyebab umum pincang mendadak pada anak sekitar 3 sampai 10 tahun, sering setelah infeksi virus, dan biasanya membaik dalam satu sampai dua minggu. Gejalanya bisa mirip infeksi sendi yang serius, jadi pemeriksaan dokter tetap penting.</div>', bottom=250))


os.makedirs(OUT, exist_ok=True)
for i, s in enumerate(A, 1): open(os.path.join(OUT, f"s{i}.html"), "w").write(s)
