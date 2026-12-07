"""Jalur A2 (8 Des 2026: Sfingter Esofagus Bawah) · personifikasi + maskot · sistem desain v2 (Impeccable, 14 Nov 2026).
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


# ---------- ilustrasi: Sfingter Esofagus Bawah / Si Pintu Lambung ----------
def ban(cx, cy, r):
    a = 0.7071 * r
    return f'<g fill="none" stroke-linecap="round"><circle cx="{cx}" cy="{cy}" r="{r}" stroke="#1B1B1F" stroke-width="30"/><line x1="{cx-a}" y1="{cy-a}" x2="{cx+a}" y2="{cy+a}" stroke="#1B1B1F" stroke-width="30"/><circle cx="{cx}" cy="{cy}" r="{r}" stroke="#B5483A" stroke-width="20"/><line x1="{cx-a}" y1="{cy-a}" x2="{cx+a}" y2="{cy+a}" stroke="#B5483A" stroke-width="20"/></g>'

def _eyes(dy=0, brow=False):
    b = '<path d="M 205 165 L 238 177 M 305 165 L 272 177" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>' if brow else ''
    return f'<circle cx="238" cy="220" r="25" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/><circle cx="278" cy="220" r="25" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/><circle cx="243" cy="{225+dy}" r="10" fill="#1B1B1F"/><circle cx="283" cy="{225+dy}" r="10" fill="#1B1B1F"/><circle cx="246" cy="{221+dy}" r="3" fill="#FFFDF6"/><circle cx="286" cy="{221+dy}" r="3" fill="#FFFDF6"/>{b}'
def e_calm(): return _eyes() + '<path d="M 240 282 Q 258 296 276 282" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'
def e_worried(): return _eyes(2, True) + '<path d="M 240 296 Q 258 278 276 296" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'
def e_happy(): return '<path d="M 218 228 Q 238 200 258 228 M 262 228 Q 282 200 302 228" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/><path d="M 236 276 Q 258 304 282 276" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>'

RING = "M 150 40 C 214 40 252 92 252 150 C 252 212 210 250 150 250 C 90 250 48 212 48 150 C 48 92 86 40 150 40 Z"
def body(eyes):
    # cincin otot merah muda (tampak depan), flat 3 nada, outline tinta 7px, bayangan datar
    return f'''<path d="{RING}" fill="#B4566A" transform="translate(9 9)"/>
<path d="{RING}" fill="#EE93A3" stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round"/>
<path d="M 64 150 C 64 104 100 66 150 64 C 200 66 236 104 236 150" fill="none" stroke="#1B1B1F" stroke-width="5" stroke-linecap="round" opacity=".35"/>
<path d="M 88 140 C 92 110 110 90 132 82" fill="none" stroke="#F9C9D1" stroke-width="12" stroke-linecap="round"/>
<g transform="translate(-108 -72)">{eyes}</g>'''

def mascot(size, eyes, shadow="#BCCADA"):
    return f'''<svg width="{size}" height="{size}" viewBox="0 0 300 300" role="img" aria-label="Si Pintu Lambung">
<ellipse cx="150" cy="276" rx="100" ry="12" fill="{shadow}"/>{body(eyes)}</svg>'''

prone_icon = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">
<rect x="30" y="196" width="240" height="40" rx="14" fill="#9FC3E6"/>
<path d="M 70 196 C 70 140 120 130 170 140 C 210 148 226 170 226 196 Z" fill="#F7E3A8"/>
<circle cx="78" cy="168" r="34" fill="#F2C9A5"/>
<path d="M 56 150 C 66 132 92 130 104 146" fill="none" stroke-width="6"/>
<path d="M 140 196 L 150 176" fill="none" stroke-width="6"/>
</g>"""
water_icon = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">
<path d="M 96 60 L 204 60 L 190 240 L 110 240 Z" fill="#FFFDF6"/>
<path d="M 103 130 L 197 130 L 190 240 L 110 240 Z" fill="#9FC3E6"/>
<path d="M 96 60 L 204 60 L 190 240 L 110 240 Z" fill="none"/>
<path d="M 124 150 L 120 214" fill="none" stroke="#DDEBF7" stroke-width="10"/>
</g>"""

def ban_pair(w=790, h=350, shadow="#BCCADA"):
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 790 350" role="img" aria-label="Bayi tidur tengkurap dan segelas air putih dicoret">
<ellipse cx="260" cy="330" rx="110" ry="12" fill="{shadow}"/><ellipse cx="525" cy="330" rx="110" ry="12" fill="{shadow}"/>
<g transform="translate(148 73) scale(0.75)">{prone_icon}</g><g transform="translate(413 73) scale(0.75)">{water_icon}</g>{ban(260,190,110)}{ban(525,190,110)}</svg>'''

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
SOFT_SELLING = False   # Jalur A2: selalu tanpa promosi
RPP_LINE = ''

# ===== Sfingter Esofagus Bawah / Si Pintu Lambung (thread Threads 7 Des 2026) =====
A = []
A.append(page(1, f'''
<div class="title" style="font-size:72px">Bayi yang sering gumoh setelah menyusu {hl("bukan karena bundanya")} salah menyusui.</div>
<div class="g40"></div>
<div class="lead red" style="font-weight:700">Dan bayinya jangan ditidurkan tengkurap atau diberi air putih supaya “susunya turun”.</div>
<div class="grow"></div>
<div style="display:flex;justify-content:center">{ban_pair(760,337)}</div>''', SWIPE_A))
A.append(page(2, f'''
<div class="label">Namaku Sfingter Esofagus Bawah. Julukanku Si Pintu Lambung.</div>
<div class="g24"></div>
<div class="display" style="font-size:80px">Kamu mengira ASI bundanya kebanyakan.</div>
<div class="g24"></div>
<div class="title">{hl("Aku pintu yang masih belajar menutup.")}</div>
<div class="g40"></div>
<div class="text">Aku cincin otot di ujung bawah kerongkongan, tepat di atas lambung. Tugasku menutup rapat supaya susu yang sudah masuk tidak naik lagi.</div>
<div class="grow"></div>
<div class="row">{mascot(240, e_worried())}<div class="small" style="max-width:440px">Pada bayi, aku masih longgar, kerongkongannya pendek, dan lambungnya kecil.</div></div>'''))
A.append(page(3, f'''
<div class="display" style="font-size:84px">Kenapa sarannya {hl("keliru?")}</div>
<div class="g56"></div>
<div class="item"><div class="label">Tidur tengkurap berbahaya</div><div class="text">Tidur tengkurap meningkatkan risiko kematian mendadak pada bayi. Bayi yang gumoh tetap dianjurkan tidur telentang.</div></div>
<div class="g32"></div><div class="rule"></div><div class="g32"></div>
<div class="item"><div class="label">Air putih mengurangi asupan susu</div><div class="text">Air putih untuk bayi di bawah enam bulan bisa mengurangi asupan susunya. Mengurangi menyusui karena takut juga bukan jalan keluar.</div></div>
<div class="grow" style="min-height:48px"></div>
<div class="lead red" style="font-weight:700">Seperti engsel lemari baru: lemarinya tidak rusak, engselnya hanya butuh waktu.</div>'''))
A.append(page(4, f'''
<div class="display">Wahai {hl("guru:")}</div>
<div class="g56"></div>
<div class="steps">
<div class="step"><div class="num">1</div><div class="text"><b>Beri kelonggaran</b> pada rekan guru yang baru punya bayi; banyak yang kurang tidur karena hal seperti ini.</div></div>
<div class="step"><div class="num">2</div><div class="text"><b>Jelaskan</b> cincin otot (sfingter) lewat contoh gumoh saat membahas sistem pencernaan.</div></div>
<div class="step"><div class="num">3</div><div class="text"><b>Luruskan</b> mitos “ASI kebanyakan” bila muncul di diskusi kelas.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, e_calm())}<div class="bubble">Aku belum<br>selesai tumbuh.</div></div>'''))
A.append(page(5, f'''
<div class="display" style="font-size:88px">Untuk {hl("Ayah dan Bunda:")}</div>
<div class="g56"></div>
<div class="steps" style="gap:36px">
<div class="bul"><div class="dot"></div><div class="text">Sendawakan bayi dan gendong tegak sebentar setelah menyusu.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Tetap tidurkan telentang; jangan beri air putih sebelum 6 bulan tanpa saran tenaga kesehatan.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Periksakan bila muntah menyemprot berulang, berwarna hijau atau berdarah, berat badan tidak naik, bayi menolak menyusu, sesak, atau sangat rewel.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(180, e_calm())}<div class="bubble">Telentang,<br>selalu.</div></div>'''))
A.append(page(6, f'''
<div class="lead">Aku pintu kecil yang sedang belajar menutup. Beri aku waktu beberapa bulan. Sementara itu, peluk bayimu dan siapkan kain lap.</div>
<div class="g56"></div>
<div class="title">Kamu tidak salah menyusui. {hl("Aku hanya belum selesai tumbuh.")}</div>
<div class="g24"></div>
<div class="lead red" style="font-weight:700">Salam, Si Pintu Lambung.</div>
<div class="grow"></div>
<div class="row" style="gap:20px"><div class="card" style="flex:1"><div class="lead" style="font-weight:800;font-size:40px;line-height:1.2">Simpan, kirim ke keluarga yang baru punya bayi, lalu follow untuk mitos berikutnya.</div>{RPP_LINE}</div>{mascot(170, e_happy())}</div>''',
'<div class="note">Ceritanya fiksi. Yang nyata: gumoh pada bayi sehat sangat umum, sering memuncak sekitar usia 4 bulan, dan biasanya jauh berkurang menjelang usia 1 tahun; tidur telentang dianjurkan. Sebagian kecil bayi punya penyakit refluks atau kondisi lain yang perlu diperiksa.</div>', bottom=250))


os.makedirs(OUT, exist_ok=True)
for i, s in enumerate(A, 1): open(os.path.join(OUT, f"s{i}.html"), "w").write(s)
