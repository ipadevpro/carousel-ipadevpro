"""Jalur A · personifikasi + maskot · sistem desain v2 (Impeccable, 14 Nov 2026).
Pakai: salin file ini ke <folder>/src/, ganti isi daftar A (6 slide) dan maskot/ilustrasi bila tokohnya lain, lalu
  python3 gen_faring.py <outdir>     -> s1.html..s6.html
  node template/render_html.js <outdir> <outdir>   -> slide1..6.jpg (1080x1350)
Aturan sistem ada di PIPELINE.md bagian "Sistem desain v2".
Maskot: flat 3 nada, outline tinta 7px, bayangan datar #BCCADA.
"""
import os, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))

INK = "#1B1B1F"; GREY = "#5E594E"; RED = "#B5483A"; PAPER = "#FBF3DF"; CARD = "#FFFDF6"; HLC = "#FFE14D"

# ---------- ilustrasi: Sel Beta / Si Pembuka Pintu Gula ----------
def ban(cx, cy, r):
    a = 0.7071 * r
    return f'<g fill="none" stroke-linecap="round"><circle cx="{cx}" cy="{cy}" r="{r}" stroke="#1B1B1F" stroke-width="30"/><line x1="{cx-a}" y1="{cy-a}" x2="{cx+a}" y2="{cy+a}" stroke="#1B1B1F" stroke-width="30"/><circle cx="{cx}" cy="{cy}" r="{r}" stroke="#B5483A" stroke-width="20"/><line x1="{cx-a}" y1="{cy-a}" x2="{cx+a}" y2="{cy+a}" stroke="#B5483A" stroke-width="20"/></g>'

def _eyes(dy=0, brow=False):
    b = '<path d="M 205 165 L 238 177 M 305 165 L 272 177" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>' if brow else ''
    return f'<circle cx="238" cy="220" r="25" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/><circle cx="278" cy="220" r="25" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/><circle cx="243" cy="{225+dy}" r="10" fill="#1B1B1F"/><circle cx="283" cy="{225+dy}" r="10" fill="#1B1B1F"/><circle cx="246" cy="{221+dy}" r="3" fill="#FFFDF6"/><circle cx="286" cy="{221+dy}" r="3" fill="#FFFDF6"/>{b}'

def e_calm(): return _eyes() + '<path d="M 240 282 Q 258 296 276 282" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'
def e_worried(): return _eyes(2, True) + '<path d="M 240 296 Q 258 278 276 296" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'
def e_happy(): return '<path d="M 218 228 Q 238 200 258 228 M 262 228 Q 282 200 302 228" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/><path d="M 236 276 Q 258 304 282 276" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>'

CELL = "M 150 46 C 214 44 252 92 250 152 C 248 214 210 262 148 262 C 88 262 50 218 50 156 C 50 92 88 48 150 46 Z"
KEY = """<g transform="translate(218 196) rotate(-30)" stroke="#1B1B1F" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
<circle cx="0" cy="0" r="24" fill="#F2B73D"/><circle cx="0" cy="0" r="9" fill="#FBF3DF"/>
<path d="M 22 -6 L 78 -6 L 78 6 L 66 6 L 66 20 L 56 20 L 56 6 L 22 6 Z" fill="#F2B73D"/></g>"""
def body(eyes, key=True):
    # sel bulat: flat 3 nada jingga lembut, outline tinta 7px, bayangan datar, butiran insulin kecil di dalam
    return f'''<path d="{CELL}" fill="#D98A5F" transform="translate(9 9)"/>
<path d="{CELL}" fill="#F5B48C" stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round"/>
<path d="M 82 112 C 90 86 110 68 136 62" fill="none" stroke="#FCD8BF" stroke-width="12" stroke-linecap="round"/>
<g fill="#D98A5F"><circle cx="92" cy="200" r="9"/><circle cx="118" cy="228" r="7"/><circle cx="196" cy="232" r="8"/><circle cx="212" cy="96" r="7"/></g>
<g transform="translate(-108 -92)">{eyes}</g>{KEY if key else ''}'''

def mascot(size, eyes, shadow="#BCCADA", key=True):
    return f'''<svg width="{size}" height="{size}" viewBox="0 0 300 300" role="img" aria-label="Sel Beta">
<ellipse cx="150" cy="284" rx="100" ry="12" fill="{shadow}"/>{body(eyes, key)}</svg>'''

pills = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">
<rect x="72" y="104" width="120" height="160" rx="20" fill="#5F8FB8" stroke-width="0" transform="translate(9 9)"/>
<rect x="72" y="104" width="120" height="160" rx="20" fill="#9EC3E2"/>
<rect x="64" y="70" width="136" height="40" rx="12" fill="#FFFDF6"/>
<rect x="92" y="150" width="80" height="64" rx="8" fill="#FFFDF6"/>
<path d="M 108 172 L 156 172 M 108 194 L 144 194" stroke="#9EC3E2" stroke-width="7"/>
<path d="M 86 128 L 86 236" stroke="#D3E5F3" stroke-width="10"/></g>"""
glass = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">
<path d="M 70 84 L 190 84 L 176 262 L 84 262 Z" fill="#8FB0D0" stroke-width="0" transform="translate(9 9)"/>
<path d="M 70 84 L 190 84 L 176 262 L 84 262 Z" fill="#E4EFF9"/>
<path d="M 76 150 L 184 150 L 176 262 L 84 262 Z" fill="#9EC3E2"/>
<path d="M 92 172 L 98 240" stroke="#D3E5F3" stroke-width="10"/></g>"""

def ban_pair(w=790, h=350, shadow="#BCCADA"):
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 790 350" role="img" aria-label="Obat cacing dan gelas air dicoret">
<ellipse cx="260" cy="330" rx="110" ry="12" fill="{shadow}"/><ellipse cx="525" cy="330" rx="110" ry="12" fill="{shadow}"/>
<g transform="translate(130 0)">{pills}</g><g transform="translate(395 0)">{glass}</g>{ban(260,190,110)}{ban(525,190,110)}</svg>'''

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

SOFT_SELLING = False   # A2 sore Selasa 15 Des 2026: tanpa promosi produk
RPP_LINE = '<div class="g16"></div><div class="rpp">Mau mengangkat kasus seperti ini jadi soal HOTS sistem ekskresi? <b>Komentar RPP</b>, saya kirim link preview gratis generatornya lewat DM.</div>' if SOFT_SELLING else ''

# ===== Sel Beta / Si Pembuka Pintu Gula (thread Threads 11 Des 2026) =====
A = []
A.append(page(1, f'''
<div class="title" style="font-size:66px">Anak yang tiba-tiba sering pipis, haus terus, dan makin kurus {hl("bukan tanda cacingan.")}</div>
<div class="g40"></div>
<div class="lead red" style="font-weight:700">Jangan cuma diberi obat cacing. Jangan juga dikurangi minumnya supaya tidak bolak-balik ke kamar mandi.</div>
<div class="g32"></div>
<div class="small">Apalagi bila ia mulai mengompol lagi, padahal sudah bertahun-tahun tidak.</div>
<div class="grow"></div>
<div style="display:flex;justify-content:center">{ban_pair(720,319)}</div>''', SWIPE_A))
A.append(page(2, f'''
<div class="label">Namaku Sel Beta. Julukanku Si Pembuka Pintu Gula.</div>
<div class="g24"></div>
<div class="display" style="font-size:84px">Kamu mengira ini cacingan.</div>
<div class="g24"></div>
<div class="title">{hl("Aku yang berhenti bekerja.")}</div>
<div class="g40"></div>
<div class="text">Aku sel kecil di pankreas yang membuat insulin, kunci yang membuka pintu sel supaya gula dari makanan bisa masuk dan dipakai sebagai tenaga. Pada sebagian anak, sistem kekebalan keliru menyerangku sampai aku tak bisa bekerja lagi.</div>
<div class="grow"></div>
<div class="row">{mascot(230, e_worried())}<div class="small" style="max-width:440px">Bukan karena terlalu banyak makan permen, dan bukan karena salah pola asuh.</div></div>'''))
A.append(page(3, f'''
<div class="display" style="font-size:76px">Kenapa pipis, haus, {hl("lalu kurus?")}</div>
<div class="g56"></div>
<div class="item"><div class="label">Gula tertahan di darah</div><div class="text">Tanpa insulin, gula tidak bisa masuk ke sel. Ginjal membuang kelebihannya lewat pipis sambil menarik banyak air. Itu sebabnya ia sering pipis dan haus.</div></div>
<div class="g32"></div><div class="rule"></div><div class="g32"></div>
<div class="item"><div class="label">Selnya kelaparan</div><div class="text">Tubuh lalu membakar lemak dan otot. Itu sebabnya ia makin kurus padahal makannya banyak.</div></div>
<div class="grow" style="min-height:48px"></div>
<div class="lead red" style="font-weight:700">Seperti gudang penuh beras yang kuncinya hilang: penghuninya tetap kelaparan.</div>'''))
A.append(page(4, f'''
<div class="display">Wahai {hl("guru:")}</div>
<div class="g56"></div>
<div class="steps">
<div class="step"><div class="num">1</div><div class="text"><b>Jangan dimarahi</b> murid yang tiba-tiba sangat sering izin ke toilet dan selalu membawa botol minum besar. Perhatikan polanya.</div></div>
<div class="step"><div class="num">2</div><div class="text"><b>Sampaikan ke orang tua</b> bila ia juga tampak makin kurus dan lemas.</div></div>
<div class="step"><div class="num">3</div><div class="text"><b>Beri izin</b> murid dengan diabetes tipe 1 untuk cek gula darah, makan camilan, dan ke toilet kapan saja.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, e_worried())}<div class="bubble">Aku bukan<br>cacing.</div></div>'''))
A.append(page(5, f'''
<div class="display" style="font-size:88px">Untuk {hl("Ayah dan Bunda:")}</div>
<div class="g56"></div>
<div class="steps" style="gap:36px">
<div class="bul"><div class="dot"></div><div class="text">Sering pipis, haus terus, mengompol lagi, dan berat turun adalah alasan untuk cek gula darah, bukan hanya diberi obat cacing.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Jangan mengurangi minumnya.</div></div>
<div class="bul"><div class="dot"></div><div class="text"><b>Ke IGD</b> bila anak muntah, sakit perut, napasnya cepat dan dalam, atau sangat mengantuk dan sulit dibangunkan.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, e_calm())}<div class="bubble">Cek gula darah<br>dulu, ya.</div></div>'''))
S6 = 'style="font-size:36px"' if SOFT_SELLING else ''
T6 = 'style="font-size:52px"' if SOFT_SELLING else ''
A.append(page(6, f'''
<div class="lead" {S6}>Aku bukan cacing. Aku pabrik kecil yang kehilangan pekerjanya. Anak yang hidup dengan diabetes tipe 1 tetap bisa sekolah, bermain, dan berprestasi.</div>
<div class="g40"></div>
<div class="title" {T6}>Yang ia butuhkan hanya {hl("orang dewasa yang cepat mengenali tanda-tandaku.")}</div>
<div class="g24"></div>
<div class="lead red" style="font-weight:700">Salam, Sel Beta.</div>
<div class="grow"></div>
<div class="row" style="gap:20px"><div class="card" style="flex:1"><div class="lead" style="font-weight:800;font-size:40px;line-height:1.2">Simpan, kirim ke guru dan orang tua, lalu follow untuk mitos berikutnya.</div>{RPP_LINE}</div>{mascot(170, e_happy())}</div>''',
'<div class="note">Ceritanya fiksi. Yang nyata: diabetes tipe 1 bisa muncul pada anak, gejala awalnya sering disangka cacingan atau kebiasaan ngompol, dan cek gula darah sederhana bisa mengarahkannya. Keterbatasan: sering pipis dan haus juga bisa karena penyebab lain; diagnosis dan pengobatan hanya oleh dokter.</div>', bottom=250))


os.makedirs(OUT, exist_ok=True)
for i, s in enumerate(A, 1): open(os.path.join(OUT, f"s{i}.html"), "w").write(s)
