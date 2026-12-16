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

DROP = "M 150 30 C 172 72 232 136 232 190 C 232 238 196 268 150 268 C 104 268 68 238 68 190 C 68 136 128 72 150 30 Z"
def body(eyes):
    # tetes air: flat 3 nada biru, outline tinta 7px, bayangan datar
    return f'''<path d="{DROP}" fill="#3E7FB4" transform="translate(9 9)"/>
<path d="{DROP}" fill="#7DB8E6" stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round"/>
<path d="M 98 170 C 100 140 116 112 134 90" fill="none" stroke="#D6ECFA" stroke-width="12" stroke-linecap="round"/>
<g transform="translate(-108 -48)">{eyes}</g>'''

def mascot(size, eyes, shadow="#BCCADA"):
    return f'''<svg width="{size}" height="{size}" viewBox="0 0 300 300" role="img" aria-label="Setetes Air">
<ellipse cx="150" cy="284" rx="96" ry="12" fill="{shadow}"/>{body(eyes)}</svg>'''

# gayung berisi air
gayung = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"><path d="M 60 150 L 72 250 Q 75 268 95 268 L 165 268 Q 185 268 188 250 L 200 150 Z" fill="#2F6E9E" stroke-width="0" transform="translate(9 9)"/><path d="M 60 150 L 72 250 Q 75 268 95 268 L 165 268 Q 185 268 188 250 L 200 150 Z" fill="#5FA3D6"/><ellipse cx="130" cy="150" rx="70" ry="16" fill="#BFE0F6"/><path d="M 196 170 L 268 120" fill="none" stroke-width="22"/><path d="M 196 170 L 268 120" fill="none" stroke="#5FA3D6" stroke-width="10"/><path d="M 80 175 L 88 240" fill="none" stroke="#A9D3F1" stroke-width="10"/></g>"""
# lap kain
lap = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"><path d="M 60 110 Q 100 92 140 110 Q 180 128 210 108 L 222 250 Q 182 272 142 252 Q 102 232 70 254 Z" fill="#B0703A" stroke-width="0" transform="translate(9 9)"/><path d="M 60 110 Q 100 92 140 110 Q 180 128 210 108 L 222 250 Q 182 272 142 252 Q 102 232 70 254 Z" fill="#E8A66A"/><path d="M 92 140 L 98 222 M 132 146 L 138 232 M 172 142 L 180 236" fill="none" stroke="#C47F44" stroke-width="7"/></g>"""

def ban_pair(w=790, h=350, shadow="#BCCADA"):
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 790 350" role="img" aria-label="Gayung air dan lap dicoret">
<ellipse cx="260" cy="330" rx="110" ry="12" fill="{shadow}"/><ellipse cx="525" cy="330" rx="110" ry="12" fill="{shadow}"/>
<g transform="translate(120 0)">{gayung}</g><g transform="translate(390 0)">{lap}</g>{ban(260,190,110)}{ban(525,190,110)}</svg>'''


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
SOFT_SELLING = True   # Kamis 17 Des 2026 (WIB, tanggal tayang): hari jalur B, soft selling di jalur A pagi
RPP_LINE = '<div class="g16"></div><div class="rpp">Menyusun LKPD praktikum yang memuat langkah keselamatan? <b>Komentar RPP</b>, saya kirim link preview gratis generator LKPD & soal HOTS buatan saya lewat DM.</div>' if SOFT_SELLING else ''

# ===== Setetes Air / Si Peledak Wajan (thread Threads 16 Des 2026) =====
A = []
A.append(page(1, f'''
<div class="title" style="font-size:72px">Minyak goreng terbakar di wajan? {hl("Jangan siram air.")}</div>
<div class="g40"></div>
<div class="lead red" style="font-weight:700">Jangan dikibas lap. Jangan diangkat lari ke kamar mandi.</div>
<div class="g40"></div>
<div class="small">Satu gayung air bisa mengubah api sebesar telapak tangan menjadi bola api setinggi langit-langit.</div>
<div class="grow"></div>
<div style="display:flex;justify-content:center">{ban_pair(840,372)}</div>''', SWIPE_A))
A.append(page(2, f'''
<div class="label">Namaku Setetes Air.<br>Julukanku Si Peledak Wajan.</div>
<div class="g24"></div>
<div class="display" style="font-size:84px">Kamu mengira aku penyelamat.</div>
<div class="g24"></div>
<div class="title">{hl("Di wajan menyala, aku musuh.")}</div>
<div class="g40"></div>
<div class="text">Biasanya aku memadamkan api unggun dan mendinginkan luka bakar. Tapi di wajan berisi minyak yang terbakar, aku berubah jadi bahaya paling besar di dapur.</div>
<div class="grow"></div>
<div class="row">{mascot(240, e_worried())}<div class="small" style="max-width:440px">Api butuh tiga hal: bahan bakar, panas, dan oksigen.</div></div>'''))
A.append(page(3, f'''
<div class="display" style="font-size:84px">Kenapa air {hl("memperparah?")}</div>
<div class="g56"></div>
<div class="item"><div class="label">Aku tenggelam, lalu menguap</div><div class="text">Aku lebih berat daripada minyak. Aku jatuh ke dasar wajan yang jauh lebih panas dari titik didihku (100°C), lalu berubah jadi uap dalam sekejap.</div></div>
<div class="g32"></div><div class="rule"></div><div class="g32"></div>
<div class="item"><div class="label">Uapku meledak ke atas</div><div class="text">Volume uap air kira-kira 1.600 kali volume air cairnya. Uap itu menyemburkan butiran minyak menyala ke wajah, tangan, gorden, dan langit-langit.</div></div>
<div class="grow" style="min-height:48px"></div>
<div class="lead red" style="font-weight:700">Api di satu wajan berubah menjadi api di seluruh dapur.</div>'''))
A.append(page(4, f'''
<div class="display">Wahai {hl("guru:")}</div>
<div class="g56"></div>
<div class="steps" style="gap:40px">
<div class="step"><div class="num">1</div><div class="text"><b>Saat praktikum pemanasan,</b> siapkan penutup logam atau kain tahan api di dekat pembakar. Ajarkan “tutup, jangan siram” untuk api minyak.</div></div>
<div class="step"><div class="num">2</div><div class="text"><b>Jadikan contoh nyata perubahan wujud:</b> air menguap dan mengembang ratusan kali lipat.</div></div>
<div class="step"><div class="num">3</div><div class="text"><b>Latih murid menghafal</b> nomor darurat pemadam kebakaran: 113.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, e_calm())}<div class="bubble">Tutup,<br>jangan siram.</div></div>'''))
A.append(page(5, f'''
<div class="display" style="font-size:88px">Untuk {hl("Ayah dan Bunda:")}</div>
<div class="g56"></div>
<div class="steps" style="gap:36px">
<div class="bul"><div class="dot"></div><div class="text">Matikan kompor bila aman. Tutup wajan dengan tutup logam atau loyang, lalu biarkan sampai dingin. Jangan diangkat.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Jangan pakai air, lap basah yang menetes, atau tepung.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Bila api sudah menjalar atau ada yang terluka bakar, keluar dari rumah dan hubungi 113 atau layanan darurat setempat.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, e_worried())}<div class="bubble">Tanpa udara,<br>api padam.</div></div>'''))
S6 = 'style="font-size:36px"' if SOFT_SELLING else ''
T6 = 'style="font-size:54px"' if SOFT_SELLING else ''
A.append(page(6, f'''
<div class="lead" {S6}>Aku tetap sahabat kalian. Aku yang mendinginkan luka bakar ringan dan memadamkan kertas dan kayu.</div>
<div class="g40"></div>
<div class="title" {T6}>Aku hanya minta satu hal: {hl("jangan lemparkan aku ke minyak yang menyala.")}</div>
<div class="g24"></div>
<div class="lead red" style="font-weight:700">Salam, Setetes Air.</div>
<div class="grow"></div>
<div class="row" style="gap:20px"><div class="card" style="flex:1"><div class="lead" style="font-weight:800;font-size:40px;line-height:1.2">Simpan, kirim ke guru dan orang tua, lalu follow untuk mitos berikutnya.</div>{RPP_LINE}</div>{mascot(170, e_happy())}</div>''',
'<div class="note">Ceritanya fiksi; air tidak bisa bicara. Yang nyata: air yang masuk ke minyak terbakar menguap seketika dan menyemburkan minyak menyala; petugas pemadam menganjurkan menutup wajan dan mematikan sumber panas. Angka 1.600 kali adalah perkiraan pada 100°C dan tekanan udara normal.</div>', bottom=240))


os.makedirs(OUT, exist_ok=True)
for i, s in enumerate(A, 1): open(os.path.join(OUT, f"s{i}.html"), "w").write(s)
