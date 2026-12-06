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


# ===== Bilirubin / Si Kuning Sisa (2026-12-07, jalur A2 sore: SOFT_SELLING False) =====
# Sumber: thread Threads 17981463612155454 (6 Des, 18.142 views, 9x). Maskot: tetes kuning kunyit bermata, flat 3 nada.
SOFT_SELLING = False
RPP_LINE = ''

def deyes(mood):
    if mood == 'happy':
        return ('<path d="M 104 196 Q 124 174 144 196 M 156 196 Q 176 174 196 196" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>'
                '<path d="M 128 230 Q 150 252 172 230" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>')
    dy = 2 if mood == 'worried' else 0
    e = '<circle cx="124" cy="194" r="21" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/><circle cx="176" cy="194" r="21" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/>'
    e += f'<circle cx="128" cy="{198+dy}" r="9" fill="#1B1B1F"/><circle cx="180" cy="{198+dy}" r="9" fill="#1B1B1F"/><circle cx="131" cy="{194+dy}" r="3" fill="#FFFDF6"/><circle cx="183" cy="{194+dy}" r="3" fill="#FFFDF6"/>'
    if mood == 'worried':
        e += '<path d="M 100 160 L 128 166 M 200 160 L 172 166" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>'
        e += '<path d="M 136 244 Q 150 232 164 244" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'
    else:
        e += '<path d="M 134 236 Q 150 248 166 236" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'
    return e

def drop(mood):
    body = 'M 150 30 C 180 84 248 140 248 190 C 248 244 204 276 150 276 C 96 276 52 244 52 190 C 52 140 120 84 150 30 Z'
    return f'''<path d="{body}" fill="#C98A12" transform="translate(9 9)"/>
<path d="{body}" fill="#F5C330" stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round"/>
<path d="M 82 196 C 82 160 100 128 124 104" fill="none" stroke="#FFE9A8" stroke-width="12" stroke-linecap="round"/>
{deyes(mood)}'''

def mascot(size, mood, shadow="#BCCADA"):
    return f'''<svg width="{size}" height="{size}" viewBox="0 0 300 300" role="img" aria-label="Tetes kuning bermata">
<ellipse cx="150" cy="290" rx="110" ry="9" fill="{shadow}"/><g transform="translate(0 0)">{drop(mood)}</g></svg>'''

sun = """<g stroke="#1B1B1F" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"><g stroke-width="12"><path d="M 140 30 L 140 62 M 140 218 L 140 250 M 30 140 L 62 140 M 218 140 L 250 140 M 62 62 L 84 84 M 196 196 L 218 218 M 218 62 L 196 84 M 84 196 L 62 218"/></g><circle cx="140" cy="140" r="62" fill="#F2B73D"/><path d="M 104 128 C 108 108 122 96 140 92" fill="none" stroke="#FFE9A8" stroke-width="10"/></g>"""
mat = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"><path d="M 40 230 L 240 230 L 220 262 L 60 262 Z" fill="#C9A27A"/><ellipse cx="140" cy="190" rx="70" ry="38" fill="#F2C94C"/><circle cx="86" cy="170" r="30" fill="#F2C94C"/><path d="M 104 160 C 110 150 120 146 130 148" fill="none" stroke="#FFE9A8" stroke-width="8"/></g>"""

def ban_one(w=400, h=350, shadow="#BCCADA"):
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 400 350" role="img" aria-label="Matahari dicoret">
<ellipse cx="200" cy="330" rx="120" ry="12" fill="{shadow}"/><g transform="translate(60 50)">{sun}</g>{ban(200,190,140)}</svg>'''

A = []
A.append(page(1, f'''
<div class="title" style="font-size:72px">Bayi yang kulitnya menguning di minggu pertama {hl("bukan karena")} bundanya kebanyakan makan kunyit.</div>
<div class="g40"></div>
<div class="lead red" style="font-weight:700">Dan bayinya jangan hanya dijemur sambil menunggu kuningnya hilang sendiri.</div>
<div class="grow"></div>
<div style="display:flex;justify-content:center">{ban_one(400,350)}</div>''', SWIPE_A))
A.append(page(2, f'''
<div class="label">Namaku Bilirubin, Si Kuning Sisa.</div>
<div class="g24"></div>
<div class="display" style="font-size:80px">Kamu mengira itu salah makan.</div>
<div class="g24"></div>
<div class="title">{hl("Aku sisa sel darah tua.")}</div>
<div class="g40"></div>
<div class="text">Biasanya hati mengolahku dan membuangku lewat kotoran. Tapi hati bayi baru lahir belum terlalu terampil, sedangkan sel darah merahnya banyak yang dipecah. Aku menumpuk, kulit tampak kuning.</div>
<div class="grow"></div>
<div class="row">{mascot(240, 'calm')}<div class="small" style="max-width:420px">Kuning ringan di minggu pertama sering wajar. Yang perlu dicek adalah kadarku.</div></div>'''))
A.append(page(3, f'''
<div class="display" style="font-size:76px">Kenapa dijemur saja {hl("keliru?")}</div>
<div class="g56"></div>
<div class="item"><div class="label">Teras bukan alat ukur</div><div class="text">Tidak ada yang tahu berapa tinggi kadarku hanya dari melihat bayi di teras. Bila terlalu tinggi, aku bisa masuk ke otak bayi.</div></div>
<div class="g32"></div><div class="rule"></div><div class="g32"></div>
<div class="item"><div class="label">Lingkaran yang terus berputar</div><div class="text">Bayi yang malas menyusu makin sedikit buang air, dan aku makin sulit dibuang. Hari demi hari, kuningnya bisa merambat sampai ke perut.</div></div>
<div class="grow" style="min-height:40px"></div>
<div class="lead red" style="font-weight:700;font-size:40px">Seperti bak mandi yang airnya terus mengalir, sementara salurannya masih kecil. Mengipasi permukaannya tidak menurunkan airnya.</div>'''))
A.append(page(4, f'''
<div class="display">Wahai {hl("guru:")}</div>
<div class="g56"></div>
<div class="steps">
<div class="step"><div class="num">1</div><div class="text"><b>Pakai contoh ini di materi sistem ekskresi:</b> hati mengolah bilirubin, empedu membuangnya.</div></div>
<div class="step"><div class="num">2</div><div class="text"><b>Jelaskan bedanya</b> cahaya terapi yang terukur dengan jemur di teras.</div></div>
<div class="step"><div class="num">3</div><div class="text"><b>Titip satu pesan</b> untuk murid yang punya adik baru lahir: kuning perlu dicek, bukan ditebak.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, 'calm')}<div class="bubble">Cek aku,<br>jangan tebak.</div></div>'''))
A.append(page(5, f'''
<div class="display" style="font-size:88px">Untuk {hl("Ayah dan Bunda:")}</div>
<div class="g56"></div>
<div class="steps" style="gap:36px">
<div class="bul"><div class="dot"></div><div class="text">Susui bayi sesering mungkin di <span class="nw">hari-hari</span> pertama.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Periksakan bila kuning muncul di 24 jam pertama, menyebar sampai perut atau kaki, atau bayi malas menyusu dan sangat mengantuk.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Segera ke fasilitas kesehatan bila tinja pucat seperti dempul atau urine pekat seperti teh.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(190, 'worried')}<div class="bubble">Periksa aku,<br>bukan jemur aku.</div></div>'''))
A.append(page(6, f'''
<div class="lead" style="font-size:38px">Aku bukan musuh. Di tubuh orang dewasa, aku hanya sisa yang dibuang setiap hari. Aku cuma butuh hati yang siap dan bantuan yang terukur.</div>
<div class="g40"></div>
<div class="title">Jangan tebak kadarku dari teras. {hl("Periksa aku.")}</div>
<div class="g24"></div>
<div class="lead red" style="font-weight:700">Salam, Si Kuning Sisa.</div>
<div class="grow"></div>
<div class="row" style="gap:20px"><div class="card" style="flex:1"><div class="lead" style="font-weight:800;font-size:40px;line-height:1.2">Simpan, kirim ke yang punya bayi baru lahir, lalu follow untuk mitos berikutnya.</div>{RPP_LINE}</div>{mascot(170, 'happy')}</div>''',
'<div class="note">Ceritanya fiksi. Yang nyata: banyak bayi baru lahir mengalami kuning ringan yang hilang sendiri, tetapi kadar tinggi perlu diperiksa dan ditangani, misalnya dengan fototerapi. Pedoman kesehatan anak tidak menganjurkan menjemur bayi sebagai pengobatan. Kunyit yang dimakan ibu tidak terbukti menyebabkan bayi kuning.</div>', bottom=290))

os.makedirs(OUT, exist_ok=True)
for i, s in enumerate(A, 1): open(os.path.join(OUT, f"s{i}.html"), "w").write(s)
