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

# ===== Kulit Liang Telinga / Si Lorong Tipis (2026-12-03, jalur A2 sore: SOFT_SELLING False) =====
# Sumber: thread Threads 17895483597621526 (29 Nov, 3.511 views, 1,4x). Maskot: daun telinga krem bermata, flat 3 nada.
SOFT_SELLING = False
RPP_LINE = ''

def eeyes(mood):
    if mood == 'happy':
        return ('<path d="M 112 150 Q 130 128 148 150 M 156 150 Q 174 128 192 150" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>'
                '<path d="M 132 188 Q 152 210 172 188" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>')
    dy = 2 if mood == 'worried' else 0
    e = '<circle cx="130" cy="146" r="21" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/><circle cx="174" cy="146" r="21" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/>'
    e += f'<circle cx="134" cy="{150+dy}" r="9" fill="#1B1B1F"/><circle cx="178" cy="{150+dy}" r="9" fill="#1B1B1F"/><circle cx="137" cy="{146+dy}" r="3" fill="#FFFDF6"/><circle cx="181" cy="{146+dy}" r="3" fill="#FFFDF6"/>'
    if mood == 'worried':
        e += '<path d="M 106 108 L 134 120 M 200 108 L 172 120" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>'
        e += '<path d="M 136 200 Q 152 186 168 200" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'
    else:
        e += '<path d="M 136 190 Q 152 204 168 190" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'
    return e

def ear(mood):
    body = 'M 150 30 C 220 30 262 80 258 140 C 254 190 220 206 206 236 C 194 262 178 284 146 284 C 112 284 96 260 100 236 C 104 214 74 200 60 168 C 40 110 80 30 150 30 Z'
    return f'''<path d="{body}" fill="#C98A5E" transform="translate(9 9)"/>
<path d="{body}" fill="#F0BE93" stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round"/>
<path d="M 84 120 C 88 86 108 64 136 56" fill="none" stroke="#FBDDC1" stroke-width="12" stroke-linecap="round"/>
<path d="M 200 92 C 236 110 240 170 206 204 C 192 218 170 226 166 248" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/><ellipse cx="190" cy="232" rx="13" ry="10" fill="#7A4A2C" stroke="#1B1B1F" stroke-width="5"/>
{eeyes(mood)}'''

def mascot(size, mood, shadow="#BCCADA"):
    return f'''<svg width="{size}" height="{size}" viewBox="0 0 300 300" role="img" aria-label="Daun telinga bermata">
<ellipse cx="152" cy="292" rx="100" ry="9" fill="{shadow}"/><g transform="translate(0 -6) ">{ear(mood)}</g></svg>'''

dropper = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"><path d="M 112 30 C 112 18 148 18 148 30 L 148 70 L 112 70 Z" fill="#1B1B1F"/><rect x="100" y="70" width="60" height="26" rx="6" fill="#5E594E"/><path d="M 92 96 L 168 96 C 186 96 196 110 196 128 L 196 250 C 196 264 186 272 172 272 L 88 272 C 74 272 64 264 64 250 L 64 128 C 64 110 74 96 92 96 Z" fill="#D9A33A"/><path d="M 64 170 L 196 170 L 196 250 C 196 264 186 272 172 272 L 88 272 C 74 272 64 264 64 250 Z" fill="#B97F1E"/><path d="M 82 126 C 84 116 90 110 100 110" fill="none" stroke="#F2D58A" stroke-width="10"/></g>"""
bud = """<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round" transform="rotate(40 130 150)"><rect x="122" y="60" width="16" height="190" rx="8" fill="#7FB7C9"/><ellipse cx="130" cy="52" rx="24" ry="36" fill="#F4EEDD"/><ellipse cx="130" cy="258" rx="24" ry="36" fill="#F4EEDD"/></g>"""

def ban_pair(w=790, h=350, shadow="#BCCADA"):
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 790 350" role="img" aria-label="Botol minyak tetes dan cotton bud dicoret">
<ellipse cx="260" cy="330" rx="110" ry="12" fill="{shadow}"/><ellipse cx="525" cy="330" rx="110" ry="12" fill="{shadow}"/>
<g transform="translate(130 30)">{dropper}</g><g transform="translate(395 40)">{bud}</g>{ban(260,190,110)}{ban(525,190,110)}</svg>'''

A = []
A.append(page(1, f'''
<div class="title" style="font-size:76px">Anak yang telinganya {hl("sakit setelah renang")} bukan anak yang cengeng.</div>
<div class="g40"></div>
<div class="lead red" style="font-weight:700">Dan telinganya jangan ditetesi minyak atau dikorek.</div>
<div class="grow"></div>
<div style="display:flex;justify-content:center">{ban_pair(760,337)}</div>''', SWIPE_A))
A.append(page(2, f'''
<div class="label">Namaku Kulit Liang Telinga. Julukanku Si Lorong Tipis.</div>
<div class="g24"></div>
<div class="display" style="font-size:80px">Kamu mengira dia manja.</div>
<div class="g24"></div>
<div class="title">{hl("Rasa sakitnya nyata.")}</div>
<div class="g40"></div>
<div class="text">Aku melapisi lorong dari daun telinga sampai gendang telinga. Aku tipis, dilindungi lapisan serumen yang sedikit berminyak. Pelindungku itu menolak air dan kuman.</div>
<div class="grow"></div>
<div class="row">{mascot(240, 'worried')}<div class="small" style="max-width:420px">Ciri khasnya: nyeri saat daun telinga ditarik atau ditekan.</div></div>'''))
A.append(page(3, f'''
<div class="display" style="font-size:84px">Kenapa renang bikin {hl("sakit?")}</div>
<div class="g56"></div>
<div class="item"><div class="label">Air tertahan lama</div><div class="text">Lapisan pelindungku larut, kulitku jadi lembek, dan bakteri dari air masuk. Dalam sains disebut otitis eksterna atau swimmer’s ear.</div></div>
<div class="g32"></div><div class="rule"></div><div class="g32"></div>
<div class="item"><div class="label">Dikorek, makin bengkak</div><div class="text">Cotton bud menggores kulitku yang sudah rapuh. Tetesan minyak membuat lorongku makin bengkak dan sakitnya bertambah.</div></div>
<div class="grow" style="min-height:48px"></div>
<div class="lead red" style="font-weight:700">Seperti lecet di lutut yang direndam seharian lalu digosok kapas: bukan sembuh, malah makin lebar.</div>'''))
A.append(page(4, f'''
<div class="display">Wahai {hl("guru:")}</div>
<div class="g56"></div>
<div class="steps">
<div class="step"><div class="num">1</div><div class="text"><b>Ingatkan</b> murid memiringkan kepala dan mengeringkan telinga luar dengan handuk setelah renang.</div></div>
<div class="step"><div class="num">2</div><div class="text"><b>Percayai</b> murid yang mengeluh telinga sakit setelah renang, bukan dicap cengeng.</div></div>
<div class="step"><div class="num">3</div><div class="text"><b>Sampaikan</b> ke orang tua bila murid sulit mendengar atau terlihat kesakitan di kelas.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, 'calm')}<div class="bubble">Aku sakit,<br>bukan manja.</div></div>'''))
A.append(page(5, f'''
<div class="display" style="font-size:88px">Untuk {hl("Ayah dan Bunda:")}</div>
<div class="g56"></div>
<div class="steps" style="gap:36px">
<div class="bul"><div class="dot"></div><div class="text">Keringkan telinga luar dengan handuk dan miringkan kepala setelah berenang.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Jangan meneteskan minyak, bawang, atau cairan apa pun, dan jangan mengorek telinga tanpa saran dokter.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Bawa ke dokter bila telinga nyeri, bengkak, keluar cairan, anak demam, atau pendengarannya berkurang.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, 'worried')}<div class="bubble">Keringkan,<br>jangan dikorek.</div></div>'''))
A.append(page(6, f'''
<div class="lead">Aku hanya lorong kecil yang ingin tetap kering dan utuh. Jangan masukkan apa-apa ke dalamku. Itu sudah lebih dari cukup.</div>
<div class="g56"></div>
<div class="title">Yang dia butuhkan bukan “jangan cengeng”. {hl("Dia butuh dipercaya.")}</div>
<div class="g24"></div>
<div class="lead red" style="font-weight:700">Salam dari lorong telinga.</div>
<div class="grow"></div>
<div class="row" style="gap:20px"><div class="card" style="flex:1"><div class="lead" style="font-weight:800;font-size:40px;line-height:1.2">Simpan, kirim, lalu follow untuk mitos berikutnya.</div>{RPP_LINE}</div>{mascot(170, 'happy')}</div>''',
'<div class="note">Ceritanya fiksi. Yang nyata: otitis eksterna sering terjadi setelah berenang dan diperparah goresan di liang telinga. Nyeri telinga juga bisa karena infeksi telinga tengah atau hal lain, dan meneteskan sesuatu ke telinga bisa berbahaya, jadi perlu diperiksa dokter.</div>', bottom=250))

os.makedirs(OUT, exist_ok=True)
for i, s in enumerate(A, 1): open(os.path.join(OUT, f"s{i}.html"), "w").write(s)
