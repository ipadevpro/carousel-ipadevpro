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


# ===== Gingiva / Si Kerah Merah Muda (2026-12-04, jalur A pagi, Jumat: SOFT_SELLING False) =====
# Sumber: thread Threads 18184774678431927 (3 Des, 5.487 views, 2,4x). Maskot: gusi merah muda memeluk satu gigi, flat 3 nada.
SOFT_SELLING = False
RPP_LINE = ''
SEND_LINE = '<div class="g16"></div><div class="rpp">Kirim ke <b>orang tua atau wali kelas</b> yang sering mendengar “gusinya berdarah lagi”.</div>'

def geyes(mood):
    if mood == 'happy':
        return ('<path d="M 104 214 Q 124 192 144 214 M 156 214 Q 176 192 196 214" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>'
                '<path d="M 130 248 Q 150 268 170 248" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>')
    dy = 2 if mood == 'worried' else 0
    e = '<circle cx="124" cy="212" r="21" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/><circle cx="176" cy="212" r="21" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/>'
    e += f'<circle cx="128" cy="{216+dy}" r="9" fill="#1B1B1F"/><circle cx="180" cy="{216+dy}" r="9" fill="#1B1B1F"/><circle cx="131" cy="{212+dy}" r="3" fill="#FFFDF6"/><circle cx="183" cy="{212+dy}" r="3" fill="#FFFDF6"/>'
    if mood == 'worried':
        e += '<path d="M 98 176 L 128 186 M 202 176 L 172 186" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>'
        e += '<path d="M 134 262 Q 150 248 166 262" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'
    else:
        e += '<path d="M 134 254 Q 150 266 166 254" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'
    return e

def gum(mood):
    tooth = 'M 108 150 C 104 96 112 40 150 40 C 188 40 196 96 192 150 Z'
    body = 'M 40 210 C 40 168 64 146 96 146 C 116 146 128 160 150 160 C 172 160 184 146 204 146 C 236 146 260 168 260 210 C 260 258 214 284 150 284 C 86 284 40 258 40 210 Z'
    return f'''<path d="{tooth}" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round"/>
<path d="M 128 70 C 132 58 140 52 150 52" fill="none" stroke="#E6DDC6" stroke-width="9" stroke-linecap="round"/>
<path d="{body}" fill="#C9677A" transform="translate(9 9)"/>
<path d="{body}" fill="#F29AA8" stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round"/>
<path d="M 62 214 C 62 190 76 174 96 170" fill="none" stroke="#FFD3DA" stroke-width="12" stroke-linecap="round"/>
{geyes(mood)}'''

def mascot(size, mood, shadow="#BCCADA"):
    return f'''<svg width="{size}" height="{size}" viewBox="0 0 300 300" role="img" aria-label="Gusi merah muda bermata yang memeluk sebuah gigi">
<ellipse cx="150" cy="292" rx="112" ry="9" fill="{shadow}"/><g transform="translate(0 -6)">{gum(mood)}</g></svg>'''

bottle = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"><rect x="108" y="36" width="44" height="30" rx="6" fill="#B5483A"/><path d="M 112 66 L 148 66 L 148 92 C 176 102 190 122 190 150 L 190 254 C 190 266 182 274 170 274 L 90 274 C 78 274 70 266 70 254 L 70 150 C 70 122 84 102 112 92 Z" fill="#E8D36A"/><rect x="86" y="160" width="88" height="62" rx="10" fill="#FFFDF6"/><path d="M 88 142 C 90 128 98 118 110 112" fill="none" stroke="#F6EBB0" stroke-width="10"/></g>"""
brush = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"><rect x="112" y="118" width="36" height="160" rx="16" fill="#7FB7C9"/><rect x="104" y="40" width="52" height="86" rx="10" fill="#FFFDF6"/><path d="M 118 52 L 118 112 M 130 52 L 130 112 M 142 52 L 142 112" fill="none" stroke-width="5"/><path d="M 122 150 C 122 140 126 134 132 132" fill="none" stroke="#CDE6EE" stroke-width="8"/></g>"""

def ban_pair(w=790, h=350, shadow="#BCCADA"):
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 790 350" role="img" aria-label="Botol larutan penyegar dicoret, di sampingnya sikat gigi">
<ellipse cx="260" cy="330" rx="110" ry="12" fill="{shadow}"/><ellipse cx="525" cy="330" rx="90" ry="12" fill="{shadow}"/>
<g transform="translate(130 30)">{bottle}</g><g transform="translate(395 26)">{brush}</g>{ban(260,190,110)}</svg>'''

A = []
A.append(page(1, f'''
<div class="title" style="font-size:76px">Anak yang {hl("gusinya berdarah")} saat sikat gigi bukan karena “panas dalam”.</div>
<div class="g40"></div>
<div class="lead red" style="font-weight:700">Dan bagian yang berdarah justru jangan berhenti disikat.</div>
<div class="grow"></div>
<div style="display:flex;justify-content:center">{ban_pair(760,337)}</div>''', SWIPE_A))
A.append(page(2, f'''
<div class="label">Namaku Gingiva. Julukanku Si Kerah Merah Muda.</div>
<div class="g24"></div>
<div class="display" style="font-size:80px">Kamu mengira aku kepanasan.</div>
<div class="g24"></div>
<div class="title">{hl("Aku sedang meradang karena plak.")}</div>
<div class="g40"></div>
<div class="text">Aku gusi, jaringan yang memeluk leher setiap gigi. Aku menutup celah antara gigi dan tulang rahang supaya kuman tidak masuk. Kalau sehat, warnaku merah muda pucat dan kencang.</div>
<div class="grow"></div>
<div class="row">{mascot(240, 'calm')}<div class="small" style="max-width:420px">Darahku tanda aku butuh dibersihkan, bukan ditinggalkan.</div></div>'''))
A.append(page(3, f'''
<div class="display" style="font-size:84px">Kenapa malah {hl("makin berdarah?")}</div>
<div class="g56"></div>
<div class="item"><div class="label">Plak menempel di garis gusi</div><div class="text">Bakteri di plak membuatku bengkak dan merah. Pembuluh darahku jadi rapuh, sentuhan sikat sedikit saja membuatku berdarah.</div></div>
<div class="g32"></div><div class="rule"></div><div class="g32"></div>
<div class="item"><div class="label">Berhenti disikat, plak makin tebal</div><div class="text">Gusi makin bengkak, napas mulai bau, dan darah muncul bahkan saat menggigit apel.</div></div>
<div class="grow" style="min-height:48px"></div>
<div class="lead red" style="font-weight:700">Seperti pagar yang dikerubungi semut: berhenti menyapu di dekatnya, semutnya malah makin banyak.</div>'''))
A.append(page(4, f'''
<div class="display">Wahai {hl("guru:")}</div>
<div class="g56"></div>
<div class="steps">
<div class="step"><div class="num">1</div><div class="text"><b>Jangan sebut jorok</b> murid yang bau mulut atau gusinya berdarah. Bisa jadi dia belum tahu cara menyikat yang benar.</div></div>
<div class="step"><div class="num">2</div><div class="text"><b>Praktikkan</b> cara sikat gigi miring ke garis gusi saat materi sistem pencernaan.</div></div>
<div class="step"><div class="num">3</div><div class="text"><b>Ingatkan</b> saat sikat gigi bersama: menyikat lembut, bukan keras-keras.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, 'calm')}<div class="bubble">Sikat aku,<br>pelan-pelan.</div></div>'''))
A.append(page(5, f'''
<div class="display" style="font-size:88px">Untuk {hl("Ayah dan Bunda:")}</div>
<div class="g56"></div>
<div class="steps" style="gap:36px">
<div class="bul"><div class="dot"></div><div class="text">Jangan hentikan menyikat bagian yang berdarah. Sikat lembut dengan bulu halus, dua kali sehari.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Dampingi anak sampai tekniknya benar, termasuk sela gigi.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Ke dokter gigi bila darah tidak berkurang setelah sekitar dua minggu, gusi bernanah, gigi goyang, atau anak sering mimisan dan mudah memar.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, 'worried')}<div class="bubble">Jangan berhenti<br>menyikatku.</div></div>'''))
A.append(page(6, f'''
<div class="lead">Aku memang mudah berdarah saat sedang sakit. Tapi aku juga cepat pulih kalau dirawat setiap hari.</div>
<div class="g56"></div>
<div class="title">Yang dia butuhkan bukan larangan menyikat. {hl("Dia butuh diajari caranya.")}</div>
<div class="g24"></div>
<div class="lead red" style="font-weight:700">Salam hangat, Gingiva.</div>
<div class="grow"></div>
<div class="row" style="gap:20px"><div class="card" style="flex:1"><div class="lead" style="font-weight:800;font-size:40px;line-height:1.2">Simpan, kirim, lalu follow untuk mitos berikutnya.</div>{SEND_LINE}</div>{mascot(170, 'happy')}</div>''',
'<div class="note">Ceritanya fiksi. Yang nyata: gusi berdarah paling sering karena radang gusi (gingivitis) akibat plak, dan menyikat dengan benar membantu memulihkannya. “Panas dalam” bukan istilah medis. Keluhan yang menetap perlu diperiksa dokter gigi.</div>', bottom=250))

os.makedirs(OUT, exist_ok=True)
for i, s in enumerate(A, 1): open(os.path.join(OUT, f"s{i}.html"), "w").write(s)
