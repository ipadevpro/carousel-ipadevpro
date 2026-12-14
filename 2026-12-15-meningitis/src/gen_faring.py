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

# ---------- ilustrasi: Selaput Otak / Si Pembungkus Tiga Lapis ----------
def ban(cx, cy, r):
    a = 0.7071 * r
    return f'<g fill="none" stroke-linecap="round"><circle cx="{cx}" cy="{cy}" r="{r}" stroke="#1B1B1F" stroke-width="30"/><line x1="{cx-a}" y1="{cy-a}" x2="{cx+a}" y2="{cy+a}" stroke="#1B1B1F" stroke-width="30"/><circle cx="{cx}" cy="{cy}" r="{r}" stroke="#B5483A" stroke-width="20"/><line x1="{cx-a}" y1="{cy-a}" x2="{cx+a}" y2="{cy+a}" stroke="#B5483A" stroke-width="20"/></g>'

def _eyes(dy=0, brow=False):
    b = '<path d="M 205 165 L 238 177 M 305 165 L 272 177" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>' if brow else ''
    return f'<circle cx="238" cy="220" r="25" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/><circle cx="278" cy="220" r="25" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/><circle cx="243" cy="{225+dy}" r="10" fill="#1B1B1F"/><circle cx="283" cy="{225+dy}" r="10" fill="#1B1B1F"/><circle cx="246" cy="{221+dy}" r="3" fill="#FFFDF6"/><circle cx="286" cy="{221+dy}" r="3" fill="#FFFDF6"/>{b}'

def e_calm(): return _eyes() + '<path d="M 240 282 Q 258 296 276 282" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'
def e_worried(): return _eyes(2, True) + '<path d="M 240 296 Q 258 278 276 296" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'
def e_happy(): return '<path d="M 218 228 Q 238 200 258 228 M 262 228 Q 282 200 302 228" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/><path d="M 236 276 Q 258 304 282 276" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>'

BRAIN = "M 64 168 C 44 122 72 64 128 58 C 160 42 212 52 232 92 C 262 112 258 170 238 190 C 222 234 184 248 150 246 C 110 250 72 228 64 168 Z"
def _sc(s): return f'transform="translate(150 150) scale({s}) translate(-150 -150)"'
def body(eyes):
    # selaput otak tiga lapis: lapis luar ungu muda, lapis tengah, otak merah muda; flat 3 nada, outline tinta 7px, bayangan datar
    return f'''<rect x="138" y="250" width="26" height="30" rx="12" fill="#E8A9A2" stroke="#1B1B1F" stroke-width="6"/>
<g transform="translate(9 9)"><path d="{BRAIN}" fill="#8F7BB8" {_sc(1.18)}/></g>
<path d="{BRAIN}" fill="#C9B8E8" stroke="#1B1B1F" stroke-width="5.5" {_sc(1.18)}/>
<path d="{BRAIN}" fill="#E6DCF6" stroke="#1B1B1F" stroke-width="3.5" {_sc(1.09)}/>
<path d="{BRAIN}" fill="#F4C6C0" stroke="#1B1B1F" stroke-width="5"/>
<path d="M 96 92 C 112 72 136 66 156 66" fill="none" stroke="#FBE3DF" stroke-width="11" stroke-linecap="round"/>
<path d="M 84 150 C 96 140 86 126 98 116 M 86 194 C 100 186 92 172 106 166 M 218 116 C 206 128 220 140 210 152 M 222 176 C 208 184 218 196 204 204" fill="none" stroke="#C98C86" stroke-width="6" stroke-linecap="round"/>
<g transform="translate(-103 -80)">{eyes}</g>'''

def mascot(size, eyes, shadow="#BCCADA"):
    return f'''<svg width="{size}" height="{size}" viewBox="0 0 300 300" role="img" aria-label="Selaput Otak">
<ellipse cx="150" cy="286" rx="100" ry="12" fill="{shadow}"/>{body(eyes)}</svg>'''

coin = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"><circle cx="138" cy="198" r="72" fill="#9A6414" stroke-width="0"/><circle cx="130" cy="190" r="72" fill="#F2B73D"/><circle cx="130" cy="190" r="48" fill="none" stroke="#C8902A" stroke-width="7"/><path d="M 82 160 C 92 140 108 130 124 128" fill="none" stroke="#FFE9A8" stroke-width="11"/></g>"""
pillow = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"><path d="M 50 128 Q 130 108 210 128 Q 228 190 210 252 Q 130 272 50 252 Q 32 190 50 128 Z" fill="#7FA3C6" stroke-width="0" transform="translate(9 9)"/><path d="M 50 128 Q 130 108 210 128 Q 228 190 210 252 Q 130 272 50 252 Q 32 190 50 128 Z" fill="#B9D2EA"/><path d="M 70 150 Q 130 136 190 150" fill="none" stroke="#E4EFF9" stroke-width="10"/><path d="M 80 228 Q 130 240 180 228" fill="none" stroke="#8FB0D0" stroke-width="6"/></g>"""

def ban_pair(w=790, h=350, shadow="#BCCADA"):
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 790 350" role="img" aria-label="Koin kerokan dan bantal dicoret">
<ellipse cx="260" cy="330" rx="110" ry="12" fill="{shadow}"/><ellipse cx="525" cy="330" rx="110" ry="12" fill="{shadow}"/>
<g transform="translate(130 0)">{coin}</g><g transform="translate(395 0)">{pillow}</g>{ban(260,190,110)}{ban(525,190,110)}</svg>'''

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
SOFT_SELLING = True   # Selasa 15 Des 2026 (WIB, tanggal tayang)
RPP_LINE = '<div class="g16"></div><div class="rpp">Mau mengangkat kasus seperti ini jadi soal HOTS sistem saraf? <b>Komentar RPP</b>, saya kirim link preview gratis generatornya lewat DM.</div>' if SOFT_SELLING else ''

A = []
A.append(page(1, f'''
<div class="title" style="font-size:66px">Anak yang demam tinggi, sakit kepala hebat, muntah, dan lehernya kaku {hl("bukan sedang masuk angin berat.")}</div>
<div class="g40"></div>
<div class="lead red" style="font-weight:700">Jangan dikerok lalu ditidurkan sampai besok pagi.</div>
<div class="g32"></div>
<div class="small">Bisa jadi yang sedang meradang adalah selaput pembungkus otaknya.</div>
<div class="grow"></div>
<div style="display:flex;justify-content:center">{ban_pair(760,337)}</div>''', SWIPE_A))
A.append(page(2, f'''
<div class="label">Namaku Selaput Otak. Julukanku Si Pembungkus Tiga Lapis.</div>
<div class="g24"></div>
<div class="display" style="font-size:80px">Kamu mengira ini masuk angin berat.</div>
<div class="g24"></div>
<div class="title">{hl("Aku sedang meradang.")}</div>
<div class="g40"></div>
<div class="text">Aku tiga lapis selaput yang membungkus otak dan sumsum tulang belakang. Di antara lapisanku mengalir cairan pelindung. Aku jarang diserang, tapi bila bakteri atau virus berhasil masuk, aku meradang.</div>
<div class="grow"></div>
<div class="row">{mascot(230, e_worried())}<div class="small" style="max-width:440px">Setiap gerakan menunduk menarik lapisanku yang sakit. Itulah kenapa lehernya kaku.</div></div>'''))
A.append(page(3, f'''
<div class="display" style="font-size:84px">Kenapa tidak boleh {hl("ditunggu?")}</div>
<div class="g56"></div>
<div class="item"><div class="label">Kerokan tidak sampai ke dalam tengkorak</div><div class="text">Dagunya sulit menyentuh dada, cahaya terasa menusuk. Kerokan di punggung tidak mengubah apa pun di sekeliling otaknya.</div></div>
<div class="g32"></div><div class="rule"></div><div class="g32"></div>
<div class="item"><div class="label">Bisa memburuk dalam hitungan jam</div><div class="text">Pada radang karena bakteri, anak bisa makin mengantuk, bingung, kejang, atau muncul bintik merah keunguan yang tidak pudar saat ditekan.</div></div>
<div class="grow" style="min-height:48px"></div>
<div class="lead red" style="font-weight:700">Seperti api kecil di dalam lemari: menunggu sampai pagi bukan menunggu apinya padam.</div>'''))
A.append(page(4, f'''
<div class="display">Wahai {hl("guru:")}</div>
<div class="g56"></div>
<div class="steps">
<div class="step"><div class="num">1</div><div class="text"><b>Segera hubungi orang tua</b> bila murid demam, sakit kepala hebat, muntah, dan lehernya kaku atau sangat mengantuk. Ia perlu dijemput dan dibawa ke fasilitas kesehatan.</div></div>
<div class="step"><div class="num">2</div><div class="text"><b>Jangan biarkan ia tidur sendirian</b> di UKS tanpa dipantau.</div></div>
<div class="step"><div class="num">3</div><div class="text"><b>Laporkan segera</b> bintik merah keunguan yang muncul saat demam.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, e_worried())}<div class="bubble">Aku bukan<br>masuk angin.</div></div>'''))
A.append(page(5, f'''
<div class="display" style="font-size:88px">Untuk {hl("Ayah dan Bunda:")}</div>
<div class="g56"></div>
<div class="steps" style="gap:36px">
<div class="bul"><div class="dot"></div><div class="text">Demam dengan leher kaku, silau, muntah berulang, kebingungan, kejang, atau ruam keunguan: ke IGD saat itu juga.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Pada bayi tandanya bisa berbeda: ubun-ubun menonjol, rewel sekali, atau sulit dibangunkan.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Lengkapi imunisasi sesuai jadwal. Vaksin seperti Hib dan PCV membantu menurunkan risiko beberapa jenisnya.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, e_calm())}<div class="bubble">Percayai<br>rasa curigamu.</div></div>'''))
S6 = 'style="font-size:36px"' if SOFT_SELLING else ''
T6 = 'style="font-size:50px"' if SOFT_SELLING else ''
A.append(page(6, f'''
<div class="lead" {S6}>Aku tidak meminta dikerok. Aku meminta diperiksa.</div>
<div class="g40"></div>
<div class="title" {T6}>Kebanyakan demam memang bukan karena aku. Tapi saat leher kaku dan cahaya menusuk, {hl("satu malam menunggu bisa terlalu lama.")}</div>
<div class="g24"></div>
<div class="lead red" style="font-weight:700">Salam, Selaput Otak.</div>
<div class="grow"></div>
<div class="row" style="gap:20px"><div class="card" style="flex:1"><div class="lead" style="font-weight:800;font-size:40px;line-height:1.2">Simpan, kirim ke guru dan orang tua, lalu follow untuk mitos berikutnya.</div>{RPP_LINE}</div>{mascot(170, e_happy())}</div>''',
'<div class="note">Ceritanya fiksi. Yang nyata: demam, sakit kepala, leher kaku, silau, dan penurunan kesadaran adalah tanda bahaya meningitis yang perlu penanganan segera. Keterbatasan: tidak semua tanda selalu muncul, terutama pada bayi; hanya pemeriksaan dokter yang bisa memastikan.</div>', bottom=250))


os.makedirs(OUT, exist_ok=True)
for i, s in enumerate(A, 1): open(os.path.join(OUT, f"s{i}.html"), "w").write(s)
