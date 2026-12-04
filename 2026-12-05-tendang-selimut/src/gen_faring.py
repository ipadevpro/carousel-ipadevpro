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


# ===== Hipotalamus / Si Termostat (2026-12-05, jalur A pagi Sabtu: SOFT_SELLING True) =====
# Sumber: thread Threads 18136266004768062 (4 Des, 6.732 views, 4,1x). Maskot: gumpalan otak kecil merah muda dengan termometer, flat 3 nada.
SOFT_SELLING = True
RPP_LINE = '<div class="g16"></div><div class="rpp">Mulai menyiapkan modul ajar semester genap? <b>Komentar RPP</b>, saya kirim link preview gratis generator RPP buatan saya lewat DM.</div>'

def heyes(mood):
    if mood == 'happy':
        return ('<path d="M 104 178 Q 124 156 144 178 M 156 178 Q 176 156 196 178" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>'
                '<path d="M 128 212 Q 150 234 172 212" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>')
    dy = 2 if mood == 'worried' else 0
    e = '<circle cx="124" cy="176" r="21" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/><circle cx="176" cy="176" r="21" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/>'
    e += f'<circle cx="128" cy="{180+dy}" r="9" fill="#1B1B1F"/><circle cx="180" cy="{180+dy}" r="9" fill="#1B1B1F"/><circle cx="131" cy="{176+dy}" r="3" fill="#FFFDF6"/><circle cx="183" cy="{176+dy}" r="3" fill="#FFFDF6"/>'
    if mood == 'worried':
        e += '<path d="M 98 140 L 128 150 M 202 140 L 172 150" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>'
        e += '<path d="M 134 226 Q 150 212 166 226" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'
    else:
        e += '<path d="M 134 218 Q 150 230 166 218" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'
    return e

def brain(mood):
    body = 'M 150 88 C 200 84 240 112 246 156 C 252 204 222 246 172 250 L 128 250 C 78 246 48 204 54 156 C 60 112 100 92 150 88 Z'
    folds = '<path d="M 92 128 C 108 116 124 122 132 112 M 170 108 C 182 120 200 114 214 128 M 72 196 C 84 190 88 204 98 200 M 208 200 C 218 204 222 190 232 196" fill="none" stroke="#B4626B" stroke-width="6" stroke-linecap="round"/>'
    thermo = '<g stroke="#1B1B1F" stroke-width="6" stroke-linejoin="round"><rect x="238" y="150" width="26" height="80" rx="13" fill="#FFFDF6"/><circle cx="251" cy="236" r="18" fill="#B5483A"/><rect x="246" y="184" width="10" height="44" fill="#B5483A" stroke-width="0"/></g>'
    return f'''<path d="{body}" fill="#C97A82" transform="translate(9 9)"/>
<path d="{body}" fill="#EDA3AA" stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round"/>
<path d="M 78 170 C 78 140 92 120 114 110" fill="none" stroke="#F8D3D6" stroke-width="12" stroke-linecap="round"/>
{folds}{heyes(mood)}{thermo}'''

def mascot(size, mood, shadow="#BCCADA"):
    return f'''<svg width="{size}" height="{size}" viewBox="0 0 300 300" role="img" aria-label="Gumpalan otak kecil merah muda bermata, memegang termometer">
<ellipse cx="150" cy="284" rx="110" ry="9" fill="{shadow}"/><g transform="translate(0 4)">{brain(mood)}</g></svg>'''

blanket = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"><path d="M 50 110 C 50 90 66 80 86 80 L 196 80 C 214 80 224 92 222 112 L 214 236 C 212 256 200 266 180 266 L 82 266 C 62 266 52 254 52 234 Z" fill="#4F7FA8"/><path d="M 60 140 L 214 140 M 58 190 L 216 190" fill="none" stroke="#8FB4D3" stroke-width="12"/><path d="M 60 140 L 214 140 M 58 190 L 216 190" fill="none" stroke-width="0"/><path d="M 70 110 C 74 100 80 96 92 94" fill="none" stroke="#8FB4D3" stroke-width="10"/></g>"""
sock = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"><path d="M 96 60 L 166 60 L 166 186 C 166 196 172 202 182 206 L 206 216 C 230 226 230 268 200 268 L 130 268 C 106 268 96 254 96 230 Z" fill="#D98B3A"/><rect x="96" y="60" width="70" height="34" fill="#FFFDF6"/><path d="M 96 130 L 166 130 M 96 160 L 166 160" fill="none" stroke="#F4C27A" stroke-width="10"/></g>"""

def ban_pair(w=790, h=350, shadow="#BCCADA"):
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 790 350" role="img" aria-label="Selimut tebal dan kaus kaki tebal dicoret">
<ellipse cx="260" cy="330" rx="110" ry="12" fill="{shadow}"/><ellipse cx="525" cy="330" rx="110" ry="12" fill="{shadow}"/>
<g transform="translate(124 14)">{blanket}</g><g transform="translate(372 14)">{sock}</g>{ban(260,190,110)}{ban(525,190,110)}</svg>'''

A = []
A.append(page(1, f'''
<div class="title" style="font-size:76px">Anak yang {hl("selalu menendang selimut")} saat tidur bukan anak yang bandel.</div>
<div class="g40"></div>
<div class="lead red" style="font-weight:700">Dan dia jangan dibungkus selimut tebal plus kaus kaki “biar nggak masuk angin”.</div>
<div class="grow"></div>
<div style="display:flex;justify-content:center">{ban_pair(760,337)}</div>''', SWIPE_A))
A.append(page(2, f'''
<div class="label">Namaku Hipotalamus, Si Termostat.</div>
<div class="g24"></div>
<div class="display" style="font-size:80px">Kamu mengira dia bandel.</div>
<div class="g24"></div>
<div class="title">{hl("Aku sedang membuang panas.")}</div>
<div class="g40"></div>
<div class="text">Aku bagian kecil di dasar otak yang mengatur suhu tubuh, seperti termostat AC. Menjelang tidur, aku menurunkan suhu inti tubuh sedikit dengan membuang panas lewat tangan, kaki, dan kulit.</div>
<div class="grow"></div>
<div class="row">{mascot(240, 'calm')}<div class="small" style="max-width:420px">Menendang selimut adalah cara tubuh membuka jendelanya lagi.</div></div>'''))
A.append(page(3, f'''
<div class="display" style="font-size:84px">Kenapa dibungkus itu {hl("keliru?")}</div>
<div class="g56"></div>
<div class="item"><div class="label">Selimut tebal memerangkap panas</div><div class="text">Kaki adalah jendela pembuangan panasku. Kaus kaki tebal menutup jendela itu.</div></div>
<div class="g32"></div><div class="rule"></div><div class="g32"></div>
<div class="item"><div class="label">Anak malah terbangun kepanasan</div><div class="text">Rambutnya basah oleh keringat, ia gelisah dan berguling, lalu terbangun menangis. Paginya ia lesu dan rewel.</div></div>
<div class="grow" style="min-height:48px"></div>
<div class="lead red" style="font-weight:700">Seperti mendinginkan ruangan dengan membuka jendela, lalu ada yang terus menutupnya dan menyalakan penghangat.</div>'''))
A.append(page(4, f'''
<div class="display">Wahai {hl("guru:")}</div>
<div class="g56"></div>
<div class="steps">
<div class="step"><div class="num">1</div><div class="text"><b>Jadikan contoh</b> pengaturan suhu tubuh saat materi homeostasis atau sistem saraf.</div></div>
<div class="step"><div class="num">2</div><div class="text"><b>Tanyakan dengan lembut</b> murid yang mengantuk di kelas; mungkin tidurnya terganggu. Jangan langsung dicap malas.</div></div>
<div class="step"><div class="num">3</div><div class="text"><b>Ajak murid mengamati:</b> di ruangan mana mereka tidur paling nyenyak, dan kenapa?</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, 'calm')}<div class="bubble">Dia tidak bandel,<br>dia kepanasan.</div></div>'''))
A.append(page(5, f'''
<div class="display" style="font-size:88px">Untuk {hl("Ayah dan Bunda:")}</div>
<div class="g56"></div>
<div class="steps" style="gap:36px">
<div class="bul"><div class="dot"></div><div class="text">Pakaikan piyama tipis yang menyerap keringat; jaga kamar sejuk dan berventilasi. Selimut cukup yang tipis.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Banyak bergerak saat tidur umumnya normal pada anak.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Ke dokter bila anak sering berkeringat sangat banyak di malam hari disertai demam, berat badan turun, mendengkur keras dengan jeda napas, atau sangat mengantuk di siang hari.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, 'worried')}<div class="bubble">Beri aku<br>jendela kecil.</div></div>'''))
A.append(page(6, f'''
<div class="lead" style="font-size:38px">Kalau pagi ini kamu menemukan selimut di lantai, tersenyumlah. Itu tandanya aku bekerja dengan baik.</div>
<div class="g40"></div>
<div class="title" style="font-size:56px">Yang dia butuhkan bukan dibungkus rapat. {hl("Dia butuh kamar yang sejuk.")}</div>
<div class="g24"></div>
<div class="lead red" style="font-weight:700">Salam, Hipotalamus.</div>
<div class="grow"></div>
<div class="row" style="gap:20px"><div class="card" style="flex:1"><div class="lead" style="font-weight:800;font-size:40px;line-height:1.2">Simpan, kirim, lalu follow untuk mitos berikutnya.</div>{RPP_LINE}</div>{mascot(170, 'happy')}</div>''',
'<div class="note">Ceritanya fiksi. Yang nyata: suhu inti tubuh turun menjelang dan selama tidur, tangan dan kaki berperan membuang panas, dan kepanasan bisa mengganggu tidur. “Masuk angin” bukan istilah medis. Bayi punya anjuran tidur aman tersendiri.</div>', bottom=250))

os.makedirs(OUT, exist_ok=True)
for i, s in enumerate(A, 1): open(os.path.join(OUT, f"s{i}.html"), "w").write(s)
