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

# ---------- ilustrasi ----------
INK = "#1B1B1F"

def ban(cx, cy, r):
    a = 0.7071 * r
    return f'<g fill="none" stroke-linecap="round"><circle cx="{cx}" cy="{cy}" r="{r}" stroke="#1B1B1F" stroke-width="30"/><line x1="{cx-a}" y1="{cy-a}" x2="{cx+a}" y2="{cy+a}" stroke="#1B1B1F" stroke-width="30"/><circle cx="{cx}" cy="{cy}" r="{r}" stroke="#B5483A" stroke-width="20"/><line x1="{cx-a}" y1="{cy-a}" x2="{cx+a}" y2="{cy+a}" stroke="#B5483A" stroke-width="20"/></g>'

def epi(x, y, s, eyes):
    return f'''<g transform="translate({x} {y}) scale({s})">
<circle cx="150" cy="240" r="100" fill="#9A6414" transform="translate(9 9)"/>
<circle cx="150" cy="240" r="100" fill="#F2B73D" stroke="#1B1B1F" stroke-width="7"/>
<path d="M 82 215 C 86 180 108 160 130 152" fill="none" stroke="#FFE9A8" stroke-width="12" stroke-linecap="round"/>
<g transform="translate(-108 -4)">{eyes}</g></g>'''

def _eyes(dy=0, brow=False):
    b = '<path d="M 205 165 L 238 177 M 305 165 L 272 177" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>' if brow else ''
    return f'<circle cx="238" cy="220" r="25" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/><circle cx="278" cy="220" r="25" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/><circle cx="243" cy="{225+dy}" r="10" fill="#1B1B1F"/><circle cx="283" cy="{225+dy}" r="10" fill="#1B1B1F"/><circle cx="246" cy="{221+dy}" r="3" fill="#FFFDF6"/><circle cx="286" cy="{221+dy}" r="3" fill="#FFFDF6"/>{b}'

def e_calm(): return _eyes() + '<path d="M 240 282 Q 258 296 276 282" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'
def e_worried(): return _eyes(2, True) + '<path d="M 240 296 Q 258 278 276 296" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'
def e_happy(): return '<path d="M 218 228 Q 238 200 258 228 M 262 228 Q 282 200 302 228" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/><path d="M 236 276 Q 258 304 282 276" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>'

drum = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"><path d="M 150 250 L 95 300" fill="none" stroke-width="16"/><circle cx="84" cy="300" r="12" fill="#FFFDF6"/><circle cx="104" cy="312" r="12" fill="#FFFDF6"/><path d="M 130 70 C 200 60 230 140 190 210 C 160 255 110 250 90 215 C 65 170 80 80 130 70 Z" fill="#D98B3A"/><path d="M 120 100 C 140 90 175 100 180 130" fill="none" stroke="#F4C27A" stroke-width="10"/></g>"""
syr = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"><rect x="95" y="90" width="70" height="150" rx="8" fill="#FFFDF6"/><rect x="108" y="150" width="44" height="82" fill="#F2B73D" stroke-width="0"/><rect x="95" y="90" width="70" height="150" rx="8" fill="none"/><path d="M 80 90 L 180 90 M 130 90 L 130 40 M 105 40 L 155 40" fill="none"/><path d="M 130 240 L 130 306" fill="none" stroke-width="6"/><path d="M 100 130 L 125 130 M 100 160 L 125 160 M 100 190 L 125 190" fill="none" stroke-width="5"/></g>"""

def ban_pair(w=790, h=350, shadow="#BCCADA"):
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 790 350" role="img" aria-label="Paha ayam dan jarum suntik dicoret">
<ellipse cx="260" cy="330" rx="110" ry="12" fill="{shadow}"/><ellipse cx="525" cy="330" rx="110" ry="12" fill="{shadow}"/>
<g transform="translate(130 0)">{drum}</g><g transform="translate(400 0)">{syr}</g>{ban(260,190,110)}{ban(525,190,110)}</svg>'''

def mascot(size, eyes, shadow="#BCCADA"):
    """Maskot sendiri dalam kotak persegi size x size."""
    return f'''<svg width="{size}" height="{size}" viewBox="0 0 300 300" role="img" aria-label="Leptin">
<ellipse cx="150" cy="266" rx="105" ry="12" fill="{shadow}"/>{epi(0,-100,1,eyes)}</svg>'''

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

# ===== Otot Betis / Si Pegas Belakang Kaki (2026-12-02, jalur A2 sore: SOFT_SELLING selalu False) =====
# Sumber: thread Threads 18136406857682892 (28 Nov, 4.401 views, 2,5x). Maskot: otot betis merah bata muda, flat 3 nada.
SOFT_SELLING = False
RPP_LINE = ''

def calf(mood):
    body = 'M 150 30 C 236 46 262 150 214 230 C 196 262 176 276 150 276 C 124 276 104 262 86 230 C 38 150 64 46 150 30 Z'
    e = '<circle cx="128" cy="140" r="22" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/><circle cx="172" cy="140" r="22" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/>'
    dy = 2 if mood == 'worried' else 0
    if mood == 'happy':
        e = '<path d="M 108 144 Q 128 120 148 144 M 152 144 Q 172 120 192 144" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>'
    else:
        e += f'<circle cx="132" cy="{144+dy}" r="9" fill="#1B1B1F"/><circle cx="176" cy="{144+dy}" r="9" fill="#1B1B1F"/><circle cx="135" cy="{140+dy}" r="3" fill="#FFFDF6"/><circle cx="179" cy="{140+dy}" r="3" fill="#FFFDF6"/>'
    if mood == 'worried':
        e += '<path d="M 104 102 L 132 112 M 196 102 L 168 112" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>'
    mouth = {'calm': 'M 132 196 Q 150 210 168 196', 'happy': 'M 128 192 Q 150 220 172 192', 'worried': 'M 132 206 Q 150 190 168 206'}[mood]
    return f'''<path d="{body}" fill="#A3483A" transform="translate(9 9)"/>
<path d="{body}" fill="#E07A5F" stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round"/>
<path d="M 92 120 C 94 86 112 62 138 54" fill="none" stroke="#F4B6A4" stroke-width="12" stroke-linecap="round"/>
<path d="M 98 220 Q 112 244 130 256 M 202 220 Q 188 244 170 256" fill="none" stroke="#A3483A" stroke-width="6" stroke-linecap="round"/>
{e}<path d="{mouth}" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'''

def mascot(size, mood, shadow="#BCCADA"):
    return f'''<svg width="{size}" height="{size}" viewBox="0 0 300 300" role="img" aria-label="Otot betis berbentuk gelendong bermata">
<ellipse cx="150" cy="286" rx="90" ry="11" fill="{shadow}"/>{calf(mood)}</svg>'''

pin = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round" fill="none"><path d="M 70 250 L 190 90" stroke-width="9"/><path d="M 92 262 L 206 108 C 222 86 196 64 178 84 L 86 206" /><circle cx="78" cy="262" r="22" fill="#FFFDF6"/><rect x="168" y="58" width="56" height="44" rx="10" fill="#C9CED6" transform="rotate(37 196 80)"/></g>"""
wind = """<g stroke="#1B1B1F" stroke-width="9" stroke-linecap="round" fill="none"><path d="M 50 120 L 170 120 C 210 120 210 64 176 64 C 156 64 150 84 160 94"/><path d="M 40 180 L 196 180"/><path d="M 60 240 L 160 240 C 200 240 200 292 168 292 C 150 292 144 276 152 266"/></g>"""

def ban_pair(w=790, h=350, shadow="#BCCADA"):
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 790 350" role="img" aria-label="Peniti dan angin dicoret">
<ellipse cx="260" cy="330" rx="110" ry="12" fill="{shadow}"/><ellipse cx="525" cy="330" rx="110" ry="12" fill="{shadow}"/>
<g transform="translate(130 0)">{pin}</g><g transform="translate(400 0)">{wind}</g>{ban(260,190,110)}{ban(525,190,110)}</svg>'''

A = []
A.append(page(1, f'''
<div class="title" style="font-size:72px">Anak yang terbangun menjerit karena {hl("betisnya kram")} bukan karena “kurang darah”.</div>
<div class="g40"></div>
<div class="lead red" style="font-weight:700">Dan betisnya jangan ditusuk peniti.</div>
<div class="grow"></div>
<div style="display:flex;justify-content:center">{ban_pair(760,337)}</div>''', SWIPE_A))
A.append(page(2, f'''
<div class="label">Namaku Otot Betis. Julukanku Si Pegas Belakang Kaki.</div>
<div class="g24"></div>
<div class="display" style="font-size:80px">Kamu mengira aku masuk angin.</div>
<div class="g24"></div>
<div class="title">{hl("Aku hanya lupa cara melepas.")}</div>
<div class="g40"></div>
<div class="text">Aku yang mengangkat tumitmu setiap kali kamu berjinjit, berlari, atau menendang. Kadang di tengah malam aku mengencang sendiri, dan sinyal untuk melepas belum sampai.</div>
<div class="grow"></div>
<div class="row">{mascot(240, 'calm')}<div class="small" style="max-width:420px">Kram seperti ini biasanya hanya beberapa detik sampai beberapa menit.</div></div>'''))
A.append(page(3, f'''
<div class="display" style="font-size:84px">Kenapa peniti {hl("keliru?")}</div>
<div class="g56"></div>
<div class="item"><div class="label">Tidak ada angin di dalamku</div><div class="text">Aku hanya terkunci dalam posisi mengencang. Tusukan peniti tidak membuka kunciku. Ia hanya menambah luka kecil di kulit yang bisa kemasukan kuman.</div></div>
<div class="g32"></div><div class="rule"></div><div class="g32"></div>
<div class="item"><div class="label">Yang membuka kunciku: tarikan pelan</div><div class="text">Seperti karet gelang yang tersangkut di paku: tidak perlu dilubangi, cukup ditarik pelan ke arah sebaliknya.</div></div>
<div class="grow" style="min-height:48px"></div>
<div class="lead red" style="font-weight:700">Kepanikan orang dewasa hanya membuat anak makin takut.</div>'''))
A.append(page(4, f'''
<div class="display">Wahai {hl("guru:")}</div>
<div class="g56"></div>
<div class="steps">
<div class="step"><div class="num">1</div><div class="text"><b>Bantu</b> murid yang kram saat olahraga atau upacara untuk duduk, luruskan kakinya, lalu tarik pelan ujung kakinya ke arah tubuh.</div></div>
<div class="step"><div class="num">2</div><div class="text"><b>Biasakan</b> pemanasan dan pendinginan sebelum dan sesudah olahraga.</div></div>
<div class="step"><div class="num">3</div><div class="text"><b>Jangan</b> menyuruh murid yang baru kram langsung lanjut berlari.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, 'calm')}<div class="bubble">Tarik pelan,<br>bukan ditusuk.</div></div>'''))
A.append(page(5, f'''
<div class="display" style="font-size:88px">Untuk {hl("Ayah dan Bunda:")}</div>
<div class="g40"></div>
<div class="steps" style="gap:30px">
<div class="bul"><div class="dot"></div><div class="text">Saat kram, luruskan kaki dan tarik pelan jari kaki ke arah lutut. Jangan ditusuk benda tajam.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Ajak anak cukup minum dan meregangkan betis sebelum tidur, terutama setelah hari yang sangat aktif.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Periksakan ke dokter bila kram sangat sering, disertai lemah otot, betis bengkak, merah, dan hangat, atau muncul setelah mulai minum obat tertentu.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(180, 'worried')}<div class="bubble">Tenang dulu,<br>baru tarik.</div></div>'''))
A.append(page(6, f'''
<div class="lead">Aku tidak bermaksud membangunkanmu. Aku hanya lelah dan lupa caranya melepas. Tarik aku pelan-pelan, dan aku akan kembali tenang.</div>
<div class="g56"></div>
<div class="title">Yang dia butuhkan bukan peniti. {hl("Dia butuh orang dewasa yang tenang.")}</div>
<div class="g24"></div>
<div class="lead red" style="font-weight:700">Salam lentur, Otot Betis.</div>
<div class="grow"></div>
<div class="row" style="gap:20px"><div class="card" style="flex:1"><div class="lead" style="font-weight:800;font-size:40px;line-height:1.2">Simpan, kirim, lalu follow untuk mitos berikutnya.</div>{RPP_LINE}</div>{mascot(170, 'happy')}</div>''',
'<div class="note">Ceritanya fiksi. Yang nyata: kram otot malam umum terjadi, termasuk pada anak dan remaja aktif, dan peregangan adalah pertolongan pertama yang lazim dianjurkan. Bukti soal penyebab dan pencegahannya masih terbatas. “Kurang darah” dan “angin” bukan penjelasan medis kram.</div>', bottom=250))

os.makedirs(OUT, exist_ok=True)
for i, s in enumerate(A, 1): open(os.path.join(OUT, f"s{i}.html"), "w").write(s)
