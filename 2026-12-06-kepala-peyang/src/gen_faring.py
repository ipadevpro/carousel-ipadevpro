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


# ===== Tulang Tengkorak Bayi / Si Lempeng Lunak (2026-12-06, jalur A2 sore: SOFT_SELLING False) =====
# Sumber: thread Threads 18150738316602254 (5 Des, 63.388 views, 34,4x). Maskot: kepala bayi bulat krem dengan garis sambungan lempeng, flat 3 nada.
SOFT_SELLING = False
RPP_LINE = ''

def beyes(mood):
    if mood == 'happy':
        return ('<path d="M 104 180 Q 124 158 144 180 M 156 180 Q 176 158 196 180" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>'
                '<path d="M 128 214 Q 150 236 172 214" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>')
    dy = 2 if mood == 'worried' else 0
    e = '<circle cx="124" cy="178" r="21" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/><circle cx="176" cy="178" r="21" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/>'
    e += f'<circle cx="128" cy="{182+dy}" r="9" fill="#1B1B1F"/><circle cx="180" cy="{182+dy}" r="9" fill="#1B1B1F"/><circle cx="131" cy="{178+dy}" r="3" fill="#FFFDF6"/><circle cx="183" cy="{178+dy}" r="3" fill="#FFFDF6"/>'
    if mood == 'worried':
        e += '<path d="M 98 142 L 128 152 M 202 142 L 172 152" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>'
        e += '<path d="M 136 228 Q 150 216 164 228" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'
    else:
        e += '<path d="M 134 220 Q 150 232 166 220" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'
    e += '<circle cx="96" cy="210" r="11" fill="#F2A08C"/><circle cx="204" cy="210" r="11" fill="#F2A08C"/>'
    return e

def head(mood):
    body = 'M 150 66 C 214 66 250 112 250 166 C 250 222 208 258 150 258 C 92 258 50 222 50 166 C 50 112 86 66 150 66 Z'
    seams = '<path d="M 150 70 C 146 92 154 108 150 126 M 150 126 C 120 120 92 112 66 118 M 150 126 C 180 120 208 112 234 118" fill="none" stroke="#C99A72" stroke-width="6" stroke-linecap="round" stroke-dasharray="2 12"/>'
    curl = '<path d="M 150 66 C 140 46 160 36 168 50" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>'
    return f'''<path d="{body}" fill="#D9A47A" transform="translate(9 9)"/>
<path d="{body}" fill="#F6D2B0" stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round"/>
<path d="M 72 176 C 70 140 84 112 108 96" fill="none" stroke="#FFE9D6" stroke-width="12" stroke-linecap="round"/>
{seams}{curl}{beyes(mood)}'''

def mascot(size, mood, shadow="#BCCADA"):
    return f'''<svg width="{size}" height="{size}" viewBox="0 0 300 300" role="img" aria-label="Kepala bayi bulat krem bermata dengan garis sambungan tengkorak">
<ellipse cx="150" cy="284" rx="110" ry="9" fill="{shadow}"/><g transform="translate(0 12)">{head(mood)}</g></svg>'''

beanpil = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"><path d="M 50 120 C 50 96 70 86 100 88 L 190 92 C 220 94 236 108 234 132 L 230 214 C 228 238 212 250 184 250 L 96 250 C 66 250 52 236 52 212 Z" fill="#7FA35A"/><path d="M 72 120 C 76 108 86 104 100 104" fill="none" stroke="#B6D18F" stroke-width="10"/><g fill="#B6D18F" stroke-width="0"><circle cx="100" cy="160" r="9"/><circle cx="140" cy="140" r="9"/><circle cx="180" cy="168" r="9"/><circle cx="120" cy="206" r="9"/><circle cx="168" cy="214" r="9"/><circle cx="200" cy="126" r="9"/></g></g>"""
donut = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round"><ellipse cx="142" cy="176" rx="104" ry="84" fill="#E58A9A"/><ellipse cx="142" cy="170" rx="42" ry="30" fill="#FBF3DF"/><path d="M 62 160 C 66 128 90 108 120 100" fill="none" stroke="#F6C2CB" stroke-width="10" stroke-linecap="round"/></g>"""

def ban_pair(w=790, h=350, shadow="#BCCADA"):
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 790 350" role="img" aria-label="Bantal kacang hijau dan bantal anti peyang dicoret">
<ellipse cx="260" cy="330" rx="110" ry="12" fill="{shadow}"/><ellipse cx="525" cy="330" rx="110" ry="12" fill="{shadow}"/>
<g transform="translate(118 20)">{beanpil}</g><g transform="translate(383 14)">{donut}</g>{ban(260,190,110)}{ban(525,190,110)}</svg>'''

A = []
A.append(page(1, f'''
<div class="title" style="font-size:76px">Kepala bayi yang {hl("peyang")} bukan karena bundanya salah menidurkan.</div>
<div class="g40"></div>
<div class="lead red" style="font-weight:700">Dan bayinya jangan diberi bantal kacang hijau atau ditidurkan tengkurap supaya “bulat”.</div>
<div class="grow"></div>
<div style="display:flex;justify-content:center">{ban_pair(760,337)}</div>''', SWIPE_A))
A.append(page(2, f'''
<div class="label">Namaku Tulang Tengkorak Bayi, Si Lempeng Lunak.</div>
<div class="g24"></div>
<div class="display" style="font-size:80px">Kamu mengira bundanya lalai.</div>
<div class="g24"></div>
<div class="title">{hl("Aku memang masih lunak.")}</div>
<div class="g40"></div>
<div class="text">Aku bukan satu tulang utuh, tapi beberapa lempeng yang disambung celah lentur. Dengan begitu aku bisa melewati jalan lahir dan memberi ruang otak yang tumbuh sangat cepat di tahun pertama.</div>
<div class="grow"></div>
<div class="row">{mascot(240, 'calm')}<div class="small" style="max-width:420px">Karena lunak, aku mudah mengikuti tekanan.</div></div>'''))
A.append(page(3, f'''
<div class="display" style="font-size:76px">Kenapa sarannya {hl("keliru?")}</div>
<div class="g56"></div>
<div class="item"><div class="label">Peyang itu fisika, bukan kelalaian</div><div class="text">Bayi memang sebaiknya tidur telentang. Kalau kepalanya selalu menoleh ke sisi yang sama, sisi itu menahan beban lebih lama.</div></div>
<div class="g32"></div><div class="rule"></div><div class="g32"></div>
<div class="item"><div class="label">Bantal dan tengkurap justru berisiko</div><div class="text">Bantal di tempat tidur bayi, termasuk bantal kacang hijau dan “anti peyang”, dikaitkan dengan risiko sesak dan kematian bayi mendadak saat tidur. Tidur tengkurap juga.</div></div>
<div class="grow" style="min-height:40px"></div>
<div class="lead red" style="font-weight:700;font-size:40px">Seperti memperbaiki cat mobil yang sedikit penyok dengan mencabut sabuk pengamannya.</div>'''))
A.append(page(4, f'''
<div class="display">Wahai {hl("guru:")}</div>
<div class="g56"></div>
<div class="steps">
<div class="step"><div class="num">1</div><div class="text"><b>Buka materi pertumbuhan manusia</b> dengan fakta ini: tengkorak bayi belum menyatu, dan itu disengaja.</div></div>
<div class="step"><div class="num">2</div><div class="text"><b>Ajak murid mencari tahu</b> apa itu ubun-ubun dan kapan ia menutup.</div></div>
<div class="step"><div class="num">3</div><div class="text"><b>Ingatkan dengan lembut:</b> komentar tentang bentuk tubuh bayi atau teman bisa menyakiti orang yang merawatnya.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, 'calm')}<div class="bubble">Ini bukan<br>salah bundanya.</div></div>'''))
A.append(page(5, f'''
<div class="display" style="font-size:88px">Untuk {hl("Ayah dan Bunda:")}</div>
<div class="g56"></div>
<div class="steps" style="gap:36px">
<div class="bul"><div class="dot"></div><div class="text">Tidurkan bayi telentang di alas datar, tanpa bantal, boneka, atau selimut tebal.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Gilir arah kepalanya, pindahkan mainan ke sisi lain, dan ajak tengkurap main saat bayi bangun dan ditunggui.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Periksakan ke dokter bila kepala tetap rata setelah beberapa bulan, bayi selalu menoleh ke satu sisi, atau ada tonjolan keras di garis tengkorak.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(190, 'worried')}<div class="bubble">Gilir arahku,<br>bukan bantalku.</div></div>'''))
A.append(page(6, f'''
<div class="lead" style="font-size:38px">Aku memang lunak sekarang, dan itu bukan kesalahan siapa pun.</div>
<div class="g40"></div>
<div class="title" style="font-size:56px">Kepala yang sedikit rata akan membaik. {hl("Napas yang terhenti tidak bisa diulang.")}</div>
<div class="g24"></div>
<div class="lead red" style="font-weight:700">Salam, Si Lempeng Lunak.</div>
<div class="grow"></div>
<div class="row" style="gap:20px"><div class="card" style="flex:1"><div class="lead" style="font-weight:800;font-size:40px;line-height:1.2">Simpan, kirim, lalu follow untuk mitos berikutnya.</div>{RPP_LINE}</div>{mascot(170, 'happy')}</div>''',
'<div class="note">Ceritanya fiksi. Yang nyata: kepala rata karena tekanan posisi (plagiosefali posisional) umum dan pada kebanyakan bayi membaik, dan pedoman tidur aman menganjurkan bayi tidur telentang tanpa bantal. Bentuk kepala yang tidak biasa juga bisa karena sambungan tengkorak menutup terlalu cepat, jadi tetap perlu diperiksa.</div>', bottom=290))

os.makedirs(OUT, exist_ok=True)
for i, s in enumerate(A, 1): open(os.path.join(OUT, f"s{i}.html"), "w").write(s)
