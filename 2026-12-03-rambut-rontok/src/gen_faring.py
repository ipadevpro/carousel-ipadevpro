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

# ===== Folikel Rambut / Si Kantong Kecil di Kulit Kepala (2026-12-03, jalur A pagi, Kamis: SOFT_SELLING True) =====
# Sumber: thread Threads 18149242639585958 (28 Nov, 4.925 views, 3,6x). Maskot: umbi folikel krem dengan sehelai rambut, flat 3 nada.
SOFT_SELLING = True
RPP_LINE = '<div class="g16"></div><div class="rpp">Modul ajar untuk supervisi belum siap? <b>Komentar RPP</b>, saya kirim link preview gratis generator RPP buatan saya lewat DM.</div>' if SOFT_SELLING else ''

def feyes(mood):
    if mood == 'happy':
        e = '<path d="M 106 196 Q 126 172 146 196 M 154 196 Q 174 172 194 196" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>'
        m = '<path d="M 128 236 Q 150 260 172 236" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>'
        return e + m
    dy = 2 if mood == 'worried' else 0
    e = '<circle cx="126" cy="192" r="22" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/><circle cx="174" cy="192" r="22" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/>'
    e += f'<circle cx="130" cy="{196+dy}" r="9" fill="#1B1B1F"/><circle cx="178" cy="{196+dy}" r="9" fill="#1B1B1F"/><circle cx="133" cy="{192+dy}" r="3" fill="#FFFDF6"/><circle cx="181" cy="{192+dy}" r="3" fill="#FFFDF6"/>'
    if mood == 'worried':
        e += '<path d="M 100 152 L 130 164 M 200 152 L 170 164" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>'
        e += '<path d="M 132 250 Q 150 234 168 250" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'
    else:
        e += '<path d="M 132 240 Q 150 254 168 240" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'
    return e

def follicle(mood):
    body = 'M 150 110 C 120 110 104 130 96 150 C 70 160 52 190 56 222 C 62 262 100 282 150 282 C 200 282 238 262 244 222 C 248 190 230 160 204 150 C 196 130 180 110 150 110 Z'
    hair = 'M 150 112 C 150 70 160 40 196 14'
    return f'''<path d="{body}" fill="#C98A5E" transform="translate(9 9)"/>
<path d="{body}" fill="#F0BE93" stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round"/>
<path d="M 76 210 C 78 184 92 168 110 162" fill="none" stroke="#FBDDC1" stroke-width="12" stroke-linecap="round"/>
<path d="{hair}" fill="none" stroke="#1B1B1F" stroke-width="16" stroke-linecap="round"/>
<path d="{hair}" fill="none" stroke="#5A3A22" stroke-width="7" stroke-linecap="round"/>
{feyes(mood)}'''

def mascot(size, mood, shadow="#BCCADA"):
    return f'''<svg width="{size}" height="{size}" viewBox="0 0 300 300" role="img" aria-label="Folikel rambut bermata dengan sehelai rambut">
<ellipse cx="150" cy="290" rx="110" ry="10" fill="{shadow}"/><g transform="translate(0 -4)">{follicle(mood)}</g></svg>'''

bottle = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"><rect x="104" y="40" width="52" height="34" rx="6" fill="#B5483A"/><path d="M 84 74 L 176 74 C 196 74 204 90 204 110 L 204 250 C 204 264 194 272 180 272 L 80 272 C 66 272 56 264 56 250 L 56 110 C 56 90 64 74 84 74 Z" fill="#7FB7C9"/><rect x="80" y="140" width="100" height="70" rx="10" fill="#FFFDF6"/><path d="M 74 104 C 76 94 82 88 92 88" fill="none" stroke="#CDE6EE" stroke-width="10"/></g>"""
jar = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"><path d="M 60 120 L 200 120 L 186 262 C 184 270 178 274 170 274 L 90 274 C 82 274 76 270 74 262 Z" fill="#8FA35A"/><rect x="50" y="98" width="160" height="28" rx="10" fill="#D9C08A"/><path d="M 92 160 C 110 150 150 150 168 160" fill="none" stroke="#C4D39A" stroke-width="10"/><path d="M 110 70 C 100 50 116 40 110 22 M 150 70 C 140 50 156 40 150 22" fill="none" stroke-width="6"/></g>"""

def ban_pair(w=790, h=350, shadow="#BCCADA"):
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 790 350" role="img" aria-label="Botol sampo dan ramuan kulit kepala dicoret">
<ellipse cx="260" cy="330" rx="110" ry="12" fill="{shadow}"/><ellipse cx="525" cy="330" rx="110" ry="12" fill="{shadow}"/>
<g transform="translate(130 30)">{bottle}</g><g transform="translate(395 30)">{jar}</g>{ban(260,190,110)}{ban(525,190,110)}</svg>'''

A = []
A.append(page(1, f'''
<div class="title" style="font-size:76px">Remaja yang rambutnya {hl("rontok segumpal")} setelah keramas tidak sedang menuju botak.</div>
<div class="g40"></div>
<div class="lead red" style="font-weight:700">Dan dia jangan dilarang keramas.</div>
<div class="grow"></div>
<div style="display:flex;justify-content:center">{ban_pair(760,337)}</div>''', SWIPE_A))
A.append(page(2, f'''
<div class="label">Namaku Folikel Rambut. Julukanku Si Kantong Kecil di Kulit Kepala.</div>
<div class="g24"></div>
<div class="display" style="font-size:80px">Kamu mengira sampo mencabutku.</div>
<div class="g24"></div>
<div class="title">{hl("Helai itu sudah lepas lebih dulu.")}</div>
<div class="g40"></div>
<div class="text">Ada sekitar seratus ribu folikel di kepalamu. Masing-masing menumbuhkan satu helai, mengistirahatkannya, lalu melepaskannya supaya helai baru bisa tumbuh dari tempat yang sama.</div>
<div class="grow"></div>
<div class="row">{mascot(240, 'calm')}<div class="small" style="max-width:420px">Helai yang lepas hanya menunggu digerakkan air dan jari.</div></div>'''))
A.append(page(3, f'''
<div class="display" style="font-size:84px">Kenapa keluarnya {hl("segumpal?")}</div>
<div class="g56"></div>
<div class="item"><div class="label">Tiga hari tidak keramas</div><div class="text">Helai yang sudah lepas dari akarnya menumpuk, lalu keluar bersamaan saat akhirnya dikeramas.</div></div>
<div class="g32"></div><div class="rule"></div><div class="g32"></div>
<div class="item"><div class="label">Dilarang keramas, makin takut</div><div class="text">Kulit kepala makin berminyak dan gatal. Setiap kali akhirnya keramas, gumpalannya makin besar dan ketakutannya makin yakin.</div></div>
<div class="grow" style="min-height:48px"></div>
<div class="lead red" style="font-weight:700">Seperti tempat sampah yang dikosongkan seminggu sekali: terlihat menggunung, padahal isinya per hari sama saja.</div>'''))
A.append(page(4, f'''
<div class="display">Wahai {hl("guru:")}</div>
<div class="g56"></div>
<div class="steps">
<div class="step"><div class="num">1</div><div class="text"><b>Tanggapi dengan tenang</b> bila murid malu karena rambutnya rontok di bangku atau seragam, bukan dengan candaan di depan kelas.</div></div>
<div class="step"><div class="num">2</div><div class="text"><b>Sampaikan dengan lembut</b> ke orang tua bila murid menarik atau memilin rambutnya sampai botak di satu titik.</div></div>
<div class="step"><div class="num">3</div><div class="text"><b>Ingat</b>, rontok banyak setelah murid sakit berat bisa muncul berbulan-bulan kemudian, bukan karena sampo.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, 'calm')}<div class="bubble">Aku melepas,<br>bukan menyerah.</div></div>'''))
A.append(page(5, f'''
<div class="display" style="font-size:88px">Untuk {hl("Ayah dan Bunda:")}</div>
<div class="g56"></div>
<div class="steps" style="gap:36px">
<div class="bul"><div class="dot"></div><div class="text">Jangan melarang anak keramas. Keramas teratur membantu menjaga kulit kepala tetap bersih.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Jangan mengoles ramuan yang membuat kulit kepala perih atau melepuh demi “menguatkan akar”.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Periksakan ke dokter bila ada bagian botak bulat, kulit kepala bersisik merah atau bernanah, atau rontok banyak terus berminggu-minggu.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, 'worried')}<div class="bubble">Keramas saja,<br>jangan takut.</div></div>'''))
A.append(page(6, f'''
<div class="lead">Aku melepaskan satu helai karena helai baru sudah siap tumbuh. Di bawah kulit kepalamu, aku sedang bekerja.</div>
<div class="g56"></div>
<div class="title">Yang dia butuhkan bukan dimarahi. {hl("Dia butuh ditenangkan.")}</div>
<div class="g24"></div>
<div class="lead red" style="font-weight:700">Salam hangat, Folikel Rambut.</div>
<div class="grow"></div>
<div class="row" style="gap:20px"><div class="card" style="flex:1"><div class="lead" style="font-weight:800;font-size:40px;line-height:1.2">Simpan, kirim, lalu follow untuk mitos berikutnya.</div>{RPP_LINE}</div>{mascot(170, 'happy')}</div>''',
'<div class="note">Ceritanya fiksi. Yang nyata: rambut punya siklus tumbuh dan istirahat, dan rontok puluhan helai per hari umumnya normal, walau tiap orang berbeda. Penyebab rontok berlebihan bisa beragam, jadi tanda di atas tetap perlu diperiksa.</div>', bottom=250))

os.makedirs(OUT, exist_ok=True)
for i, s in enumerate(A, 1): open(os.path.join(OUT, f"s{i}.html"), "w").write(s)
