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


# ===== Sel T / Si Penjaga yang Salah Sasaran (thread Threads 25 Des 2026, alopecia areata) =====
# Jalur A pagi, Sabtu: SOFT_SELLING True (sudut soal HOTS sistem imun untuk semester genap).
# Maskot baru: sel T bulat putih kebiruan dengan tonjolan reseptor, memakai topi satpam kecil.
SOFT_SELLING = True
RPP_LINE = '<div class="g16"></div><div class="rpp">Lagi menyusun soal HOTS sistem imun untuk semester genap? <b>Komentar RPP</b>, saya kirim link preview gratis lewat DM.</div>'

CELL = "M 150 78 C 214 78 252 124 252 186 C 252 248 212 290 150 290 C 88 290 48 248 48 186 C 48 124 86 78 150 78 Z"
def body(eyes):
    bumps = "".join(f'<circle cx="{x}" cy="{y}" r="13" fill="#9CC3E6" stroke="#1B1B1F" stroke-width="6"/>' for x, y in ((52, 160), (60, 238), (248, 160), (240, 240), (150, 292)))
    return f'''<g transform="translate(0 -14)">
{bumps}
<path d="{CELL}" fill="#7A9CC0" transform="translate(9 9)"/>
<path d="{CELL}" fill="#DCEBF8" stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round"/>
<path d="M 84 170 C 88 138 106 114 130 104" fill="none" stroke="#FFFFFF" stroke-width="12" stroke-linecap="round"/>
<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round">
<path d="M 92 92 C 100 52 200 52 208 92 Z" fill="#3E5C86"/>
<rect x="78" y="88" width="144" height="18" rx="9" fill="#2C4366"/>
<circle cx="150" cy="70" r="11" fill="#F2B73D" stroke-width="5"/></g>
<g transform="translate(-108 -16)">{eyes}</g></g>'''

def mascot(size, eyes, shadow="#BCCADA"):
    return f'''<svg width="{size}" height="{size}" viewBox="0 0 300 300" role="img" aria-label="Sel T">
<ellipse cx="150" cy="290" rx="100" ry="10" fill="{shadow}"/>{body(eyes)}</svg>'''

# bawang merah + alat cukur
bawang = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">
<path d="M 139 109 C 200 139 236 190 222 246 C 210 290 70 290 58 246 C 44 190 80 139 139 109 Z" fill="#6E2A4A" stroke-width="0"/>
<path d="M 130 100 C 190 130 226 180 212 236 C 200 282 60 282 48 236 C 34 180 70 130 130 100 Z" fill="#B4507E"/>
<path d="M 130 100 C 110 150 104 210 118 276 M 130 100 C 158 150 166 210 152 276" fill="none" stroke="#7E2F56" stroke-width="6"/>
<path d="M 130 100 L 122 56 M 130 100 L 142 58" fill="none" stroke="#6C8A3E" stroke-width="10"/>
<path d="M 74 200 C 76 170 90 150 104 140" fill="none" stroke="#E7A0C2" stroke-width="10"/></g>"""
cukur = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">
<rect x="99" y="129" width="78" height="168" rx="26" fill="#3C3F4A" stroke-width="0"/>
<rect x="90" y="120" width="78" height="168" rx="26" fill="#6F7686"/>
<rect x="70" y="72" width="118" height="54" rx="10" fill="#D9DCE3"/>
<path d="M 82 72 L 82 52 M 102 72 L 102 52 M 122 72 L 122 52 M 142 72 L 142 52 M 162 72 L 162 52 M 176 72 L 176 52" fill="none" stroke-width="6"/>
<rect x="112" y="168" width="34" height="56" rx="12" fill="#F2B73D" stroke-width="5"/></g>"""

def ban_pair(w=790, h=350, shadow="#BCCADA"):
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 790 350" role="img" aria-label="Bawang merah dan alat cukur dicoret">
<ellipse cx="260" cy="330" rx="110" ry="12" fill="{shadow}"/><ellipse cx="525" cy="330" rx="110" ry="12" fill="{shadow}"/>
<g transform="translate(130 0)">{bawang}</g><g transform="translate(396 0)">{cukur}</g>{ban(260,190,110)}{ban(525,190,110)}</svg>'''

A = []
A.append(page(1, f'''
<div class="title">{hl("Bulatan botak yang licin")} di kepala anak bukan karena <span class="nw">diguna-guna</span>, bukan karena kutu, dan bukan karena anaknya jorok.</div>
<div class="g40"></div>
<div class="lead red" style="font-weight:700">Jangan digosok bawang merah sampai lecet, dan jangan digundul biar “tumbuh lebat”.</div>
<div class="grow"></div>
<div style="display:flex;justify-content:center">{ban_pair(700,310)}</div>''', SWIPE_A))
A.append(page(2, f'''
<div class="label">Namaku Sel T.<br>Julukanku Si Penjaga yang Salah Sasaran.</div>
<div class="g24"></div>
<div class="display" style="font-size:80px">Kamu mengira ini guna-guna.</div>
<div class="g24"></div>
<div class="title">{hl("Ini aku, salah mengepung.")}</div>
<div class="g40"></div>
<div class="text">Aku sel darah putih yang bertugas menyerang kuman. Kadang, untuk alasan yang belum sepenuhnya dipahami, aku keliru mengira akar rambut sebagai ancaman. Folikelnya tidak mati. Ia hanya beristirahat.</div>
<div class="grow"></div>
<div class="row">{mascot(240, e_worried())}<div class="small" style="max-width:440px">Bulatan sebesar koin. Kulitnya licin, tidak bersisik, tidak gatal.</div></div>'''))
A.append(page(3, f'''
<div class="display" style="font-size:84px">Kenapa digosok {hl("keliru?")}</div>
<div class="g40"></div>
<div class="item"><div class="label">Bawang dan kemiri melukai kulit kepala</div><div class="text">Digosok keras setiap malam, kulit kepala jadi perih dan lecet. Menggundul juga tidak membuat rambut lebih lebat.</div></div>
<div class="g32"></div><div class="rule"></div><div class="g32"></div>
<div class="item"><div class="label">Gosip guna-guna melukai anaknya</div><div class="text">Ia makin malu ke sekolah, dan bisikan teman membuatnya makin cemas. Padahal ini tidak menular dan bukan soal kebersihan.</div></div>
<div class="grow" style="min-height:40px"></div>
<div class="lead red" style="font-weight:700">Seperti satpam yang salah mengenali penghuni rumah: penghuninya tidak salah apa-apa.</div>'''))
A.append(page(4, f'''
<div class="display">Wahai {hl("guru:")}</div>
<div class="g56"></div>
<div class="steps" style="gap:44px">
<div class="step"><div class="num">1</div><div class="text"><b>Lindungi</b> murid dengan bulatan botak dari ejekan dan gosip guna-guna. Tegaskan di kelas: ini tidak menular.</div></div>
<div class="step"><div class="num">2</div><div class="text"><b>Izinkan</b> topi atau kerudung bila ia merasa lebih nyaman.</div></div>
<div class="step"><div class="num">3</div><div class="text"><b>Saat mengajar sistem imun</b>, jadikan ini contoh autoimun yang mudah dipahami.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, e_calm())}<div class="bubble">Bela dia,<br>jangan gosipkan.</div></div>'''))
A.append(page(5, f'''
<div class="display" style="font-size:88px">Untuk {hl("Ayah dan Bunda:")}</div>
<div class="g40"></div>
<div class="steps" style="gap:30px">
<div class="bul"><div class="dot"></div><div class="text">Periksakan ke dokter atau dokter kulit. Jamur kulit kepala, yang bersisik, ditangani berbeda.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Jangan gosok bawang, minyak kemiri, atau ramuan sampai lecet. Jangan digundul.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Kembali ke dokter bila bulatannya bertambah atau melebar, alis atau bulu mata ikut rontok, kuku berubah, atau anak tampak sangat tertekan.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, e_calm())}<div class="bubble">Bukan salah<br>Ayah Bunda.</div></div>'''))
S6 = 'style="font-size:36px"' if SOFT_SELLING else ''
T6 = 'style="font-size:54px"' if SOFT_SELLING else ''
A.append(page(6, f'''
<div class="lead" {S6}>Aku penjaga yang salah sasaran, bukan kutukan. Pada banyak anak, rambutnya tumbuh lagi.</div>
<div class="g40"></div>
<div class="title" {T6}>Yang dia butuhkan bukan bawang merah. {hl("Dia butuh dibela, bukan digosipkan.")}</div>
<div class="g24"></div>
<div class="lead red" style="font-weight:700">Salam, Sel T.</div>
<div class="grow"></div>
<div class="row" style="gap:20px"><div class="card" style="flex:1"><div class="lead" style="font-weight:800;font-size:40px;line-height:1.2">Simpan, kirim, lalu follow untuk mitos berikutnya.</div>{RPP_LINE}</div>{mascot(170, e_happy())}</div>''',
'<div class="note">Ceritanya fiksi. Yang nyata: alopecia areata adalah gangguan autoimun pada folikel rambut, tidak menular, bukan akibat kebersihan, dan pada banyak orang rambut tumbuh kembali. Keterbatasan: penyebab pastinya belum sepenuhnya diketahui dan perjalanannya sulit diprediksi.</div>', bottom=250))


os.makedirs(OUT, exist_ok=True)
for i, s in enumerate(A, 1): open(os.path.join(OUT, f"s{i}.html"), "w").write(s)
