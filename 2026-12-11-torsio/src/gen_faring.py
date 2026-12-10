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

# ---------- ilustrasi: Tali Sperma / Si Tali Penyambung ----------
def ban(cx, cy, r):
    a = 0.7071 * r
    return f'<g fill="none" stroke-linecap="round"><circle cx="{cx}" cy="{cy}" r="{r}" stroke="#1B1B1F" stroke-width="30"/><line x1="{cx-a}" y1="{cy-a}" x2="{cx+a}" y2="{cy+a}" stroke="#1B1B1F" stroke-width="30"/><circle cx="{cx}" cy="{cy}" r="{r}" stroke="#B5483A" stroke-width="20"/><line x1="{cx-a}" y1="{cy-a}" x2="{cx+a}" y2="{cy+a}" stroke="#B5483A" stroke-width="20"/></g>'

def _eyes(dy=0, brow=False):
    b = '<path d="M 205 165 L 238 177 M 305 165 L 272 177" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>' if brow else ''
    return f'<circle cx="238" cy="220" r="25" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/><circle cx="278" cy="220" r="25" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/><circle cx="243" cy="{225+dy}" r="10" fill="#1B1B1F"/><circle cx="283" cy="{225+dy}" r="10" fill="#1B1B1F"/><circle cx="246" cy="{221+dy}" r="3" fill="#FFFDF6"/><circle cx="286" cy="{221+dy}" r="3" fill="#FFFDF6"/>{b}'

def e_calm(): return _eyes() + '<path d="M 240 282 Q 258 296 276 282" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'
def e_worried(): return _eyes(2, True) + '<path d="M 240 296 Q 258 278 276 296" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'
def e_happy(): return '<path d="M 218 228 Q 238 200 258 228 M 262 228 Q 282 200 302 228" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/><path d="M 236 276 Q 258 304 282 276" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>'

CORD = "M 150 40 C 214 40 222 76 222 116 L 222 196 C 222 246 196 264 150 264 C 104 264 78 246 78 196 L 78 116 C 78 76 86 40 150 40 Z"
def body(eyes):
    # tali tambang berpilin: flat 3 nada krem kecokelatan, outline tinta 7px, bayangan datar, lilitan di bagian bawah
    return f'''<path d="{CORD}" fill="#B58A3E" transform="translate(9 9)"/>
<path d="{CORD}" fill="#E7C27D" stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round"/>
<path d="M 98 104 C 100 80 112 62 132 56" fill="none" stroke="#F6DFAE" stroke-width="12" stroke-linecap="round"/>
<path d="M 81 196 C 120 176 160 222 219 190 M 84 228 C 120 208 165 254 214 224" fill="none" stroke="#B58A3E" stroke-width="12" stroke-linecap="round"/>
<path d="M 80 186 C 120 166 160 212 220 180 M 80 214 C 120 196 162 240 220 210 M 92 244 C 125 228 160 262 200 252" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>
<g transform="translate(-108 -92)">{eyes}</g>'''

def mascot(size, eyes, shadow="#BCCADA"):
    return f'''<svg width="{size}" height="{size}" viewBox="0 0 300 300" role="img" aria-label="Tali Sperma">
<ellipse cx="150" cy="284" rx="100" ry="12" fill="{shadow}"/>{body(eyes)}</svg>'''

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
SOFT_SELLING = False   # True pada hari Senin, Rabu, Jumat (WIB, tanggal tayang)
RPP_LINE = '<div class="g16"></div><div class="rpp">Guru yang waktunya habis di administrasi: <b>komentar RPP</b>, saya kirim link preview gratis lewat DM.</div>' if SOFT_SELLING else ''

A = []
A.append(page(1, f'''
<div class="title" style="font-size:70px">Anak laki-laki yang tiba-tiba sakit perut bawah sampai muntah {hl("bukan selalu masuk angin.")}</div>
<div class="g40"></div>
<div class="lead red" style="font-weight:700">Jangan dikerok, diurut, atau disuruh tidur dulu “nanti juga hilang”.</div>
<div class="g32"></div>
<div class="small">Bisa jadi yang sakit bukan perutnya. Dan anak sering malu menyebut tempat yang sebenarnya.</div>
<div class="grow"></div>
<div style="display:flex;justify-content:center">{ban_pair(760,337)}</div>''', SWIPE_A))
A.append(page(2, f'''
<div class="label">Namaku Tali Sperma. Julukanku Si Tali Penyambung.</div>
<div class="g24"></div>
<div class="display" style="font-size:80px">Kamu mengira ini masuk angin.</div>
<div class="g24"></div>
<div class="title">{hl("Aku sedang terpelintir.")}</div>
<div class="g40"></div>
<div class="text">Aku tali yang menggantung buah zakar, membawa pembuluh darah dan saraf ke sana. Pada sebagian anak laki-laki, buah zakar bisa berputar pada sumbunya, dan aku ikut terpelintir. Darah di dalamku tercekik.</div>
<div class="grow"></div>
<div class="row">{mascot(230, e_worried())}<div class="small" style="max-width:440px">Sakitku bisa menjalar ke perut bawah, jadi anak mengira perutnya yang sakit.</div></div>'''))
A.append(page(3, f'''
<div class="display" style="font-size:84px">Kenapa tidak boleh {hl("ditunggu?")}</div>
<div class="g56"></div>
<div class="item"><div class="label">Kerokan tidak meluruskanku</div><div class="text">Tidur juga tidak membuatku terurai. Setiap jam yang lewat, buah zakar kekurangan darah.</div></div>
<div class="g32"></div><div class="rule"></div><div class="g32"></div>
<div class="item"><div class="label">Hitungannya jam, bukan hari</div><div class="text">Setelah beberapa jam tanpa aliran darah, jaringannya bisa rusak permanen dan harus diangkat. Peluang menyelamatkannya paling tinggi di beberapa jam pertama.</div></div>
<div class="grow" style="min-height:48px"></div>
<div class="lead red" style="font-weight:700">Seperti selang yang terpelintir: tanamannya tidak layu seketika, tapi tiap jam makin sulit diselamatkan.</div>'''))
A.append(page(4, f'''
<div class="display">Wahai {hl("guru:")}</div>
<div class="g56"></div>
<div class="steps">
<div class="step"><div class="num">1</div><div class="text"><b>Jangan suruh menahan</b> sampai pulang bila murid laki-laki tiba-tiba kesakitan hebat di perut bawah atau selangkangan.</div></div>
<div class="step"><div class="num">2</div><div class="text"><b>Hubungi orang tua</b> dan sarankan langsung ke IGD.</div></div>
<div class="step"><div class="num">3</div><div class="text"><b>Ajarkan</b> di pelajaran sistem reproduksi: nyeri mendadak di area itu alasan sah untuk segera bilang, bukan hal memalukan.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, e_worried())}<div class="bubble">Aku bukan<br>masuk angin.</div></div>'''))
A.append(page(5, f'''
<div class="display" style="font-size:88px">Untuk {hl("Ayah dan Bunda:")}</div>
<div class="g56"></div>
<div class="steps" style="gap:36px">
<div class="bul"><div class="dot"></div><div class="text">Bila anak laki-laki sakit perut bawah mendadak, tanyakan dengan tenang apakah buah zakarnya juga sakit atau bengkak.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Bila ya, langsung ke IGD. Jangan dikerok, diurut, atau ditunggu.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Ajarkan sejak dini bahwa ia boleh bicara tentang tubuhnya tanpa malu.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, e_calm())}<div class="bubble">Tanya pelan,<br>lalu berangkat.</div></div>'''))
S6 = 'style="font-size:36px"' if SOFT_SELLING else ''
T6 = 'style="font-size:54px"' if SOFT_SELLING else ''
A.append(page(6, f'''
<div class="lead" {S6}>Aku bukan masuk angin. Aku tali kecil yang sedang terpelintir dan berpacu dengan waktu.</div>
<div class="g56"></div>
<div class="title" {T6}>Yang bisa menolongku bukan kerokan. {hl("Satu pertanyaan lembut, lalu segera ke rumah sakit.")}</div>
<div class="g24"></div>
<div class="lead red" style="font-weight:700">Salam, Tali Sperma.</div>
<div class="grow"></div>
<div class="row" style="gap:20px"><div class="card" style="flex:1"><div class="lead" style="font-weight:800;font-size:40px;line-height:1.2">Simpan, kirim ke guru dan orang tua anak laki-laki, lalu follow untuk mitos berikutnya.</div>{RPP_LINE}</div>{mascot(170, e_happy())}</div>''',
'<div class="note">Ceritanya fiksi. Yang nyata: torsio testis adalah kegawatan pada anak laki-laki, nyerinya bisa terasa di perut bawah, dan anak sering malu menyebut lokasinya. Keterbatasan: nyeri buah zakar juga bisa karena penyebab lain; yang bisa membedakan hanya pemeriksaan dokter, sering dibantu USG.</div>', bottom=250))


os.makedirs(OUT, exist_ok=True)
for i, s in enumerate(A, 1): open(os.path.join(OUT, f"s{i}.html"), "w").write(s)
