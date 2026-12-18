"""Jalur A · personifikasi + maskot · sistem desain v2 (Impeccable, 14 Nov 2026).
Pakai: salin file ini ke <folder>/src/, ganti isi daftar A (6 slide) dan maskot/ilustrasi bila tokohnya lain, lalu
  python3 gen_faring.py <outdir>     -> s1.html..s6.html
  node template/render_html.js <outdir> <outdir>   -> slide1..6.jpg (1080x1350)
Aturan sistem ada di PIPELINE.md bagian "Sistem desain v2".
Contoh lengkap: Leptin (2026-11-14). Maskot: flat 3 nada, outline tinta 7px, bayangan datar #BCCADA.
SOFT SELLING RPP (Selasa/Kamis/Sabtu): taruh RPP_LINE di bawah kartu CTA slide 6 (lihat contoh di bawah, tinggal aktifkan).
"""
import os, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))

INK = "#1B1B1F"; GREY = "#5E594E"; RED = "#B5483A"; PAPER = "#FBF3DF"; CARD = "#FFFDF6"; HLC = "#FFE14D"

# ---------- ilustrasi: Setetes Air / Si Peledak Wajan ----------
def ban(cx, cy, r):
    a = 0.7071 * r
    return f'<g fill="none" stroke-linecap="round"><circle cx="{cx}" cy="{cy}" r="{r}" stroke="#1B1B1F" stroke-width="30"/><line x1="{cx-a}" y1="{cy-a}" x2="{cx+a}" y2="{cy+a}" stroke="#1B1B1F" stroke-width="30"/><circle cx="{cx}" cy="{cy}" r="{r}" stroke="#B5483A" stroke-width="20"/><line x1="{cx-a}" y1="{cy-a}" x2="{cx+a}" y2="{cy+a}" stroke="#B5483A" stroke-width="20"/></g>'

def _eyes(dy=0, brow=False):
    b = '<path d="M 205 165 L 238 177 M 305 165 L 272 177" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>' if brow else ''
    return f'<circle cx="238" cy="220" r="25" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/><circle cx="278" cy="220" r="25" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/><circle cx="243" cy="{225+dy}" r="10" fill="#1B1B1F"/><circle cx="283" cy="{225+dy}" r="10" fill="#1B1B1F"/><circle cx="246" cy="{221+dy}" r="3" fill="#FFFDF6"/><circle cx="286" cy="{221+dy}" r="3" fill="#FFFDF6"/>{b}'

def e_calm(): return _eyes() + '<path d="M 240 282 Q 258 296 276 282" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'
def e_worried(): return _eyes(2, True) + '<path d="M 240 296 Q 258 278 276 296" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'
def e_happy(): return '<path d="M 218 228 Q 238 200 258 228 M 262 228 Q 282 200 302 228" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/><path d="M 236 276 Q 258 304 282 276" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>'


# ---------- ilustrasi: Imunoglobulin E / Si Alarm yang Salah Sasaran ----------
# antibodi berbentuk Y: dua lengan ungu di atas badan bulat, garis bunyi alarm kecil
def _arms(fill, stroke=True):
    s = 'stroke="#1B1B1F" stroke-width="7"' if stroke else 'stroke-width="0"'
    return (f'<rect x="130" y="34" width="44" height="130" rx="22" fill="{fill}" {s} transform="rotate(-38 152 170)"/>'
            f'<rect x="130" y="34" width="44" height="130" rx="22" fill="{fill}" {s} transform="rotate(38 152 170)"/>')
def body(eyes):
    return f'''<path d="M 62 66 L 44 52 M 54 92 L 32 90 M 238 66 L 256 52 M 246 92 L 268 90" fill="none" stroke="#B5483A" stroke-width="7" stroke-linecap="round"/>
<g transform="translate(9 9)">{_arms("#5B3F8C", False)}<circle cx="150" cy="190" r="80" fill="#5B3F8C"/></g>
{_arms("#9B7BD1")}
<circle cx="150" cy="190" r="80" fill="#9B7BD1" stroke="#1B1B1F" stroke-width="7"/>
<path d="M 96 200 C 96 168 112 140 136 128" fill="none" stroke="#CDB8F0" stroke-width="12" stroke-linecap="round"/>
<g transform="translate(-108 -40)">{eyes}</g>'''

def mascot(size, eyes, shadow="#BCCADA"):
    return f'''<svg width="{size}" height="{size}" viewBox="0 0 300 300" role="img" aria-label="Imunoglobulin E">
<ellipse cx="150" cy="284" rx="96" ry="12" fill="{shadow}"/>{body(eyes)}</svg>'''

# botol minyak kayu putih
BT = "M 104 60 L 156 60 L 156 96 Q 196 110 196 150 L 196 250 Q 196 270 176 270 L 84 270 Q 64 270 64 250 L 64 150 Q 64 110 104 96 Z"
botol = f"""<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"><path d="{BT}" fill="#3E7A4E" stroke-width="0" transform="translate(9 9)"/><path d="{BT}" fill="#7CC08E"/><rect x="98" y="30" width="64" height="34" rx="8" fill="#F2B73D"/><rect x="80" y="160" width="100" height="70" rx="10" fill="#FFFDF6"/><path d="M 96 186 L 164 186 M 96 206 L 146 206" fill="none" stroke="#3E7A4E" stroke-width="7"/><path d="M 82 136 C 86 124 94 116 104 112" fill="none" stroke="#C4E6CE" stroke-width="10"/></g>"""
# bantal UKS
BN = "M 40 150 Q 40 118 72 116 L 196 116 Q 228 118 228 150 L 228 232 Q 228 262 196 262 L 72 262 Q 40 262 40 232 Z"
bantal = f"""<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"><path d="{BN}" fill="#8FA8C4" stroke-width="0" transform="translate(9 9)"/><path d="{BN}" fill="#DCE7F3"/><path d="M 74 150 Q 134 172 194 150" fill="none" stroke="#A9BFD8" stroke-width="7"/><path d="M 62 210 C 64 186 70 172 80 164" fill="none" stroke="#FFFDF6" stroke-width="10"/></g>"""

def ban_pair(w=790, h=350, shadow="#BCCADA"):
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 790 350" role="img" aria-label="Botol minyak kayu putih dan bantal UKS dicoret">
<ellipse cx="260" cy="330" rx="110" ry="12" fill="{shadow}"/><ellipse cx="525" cy="330" rx="110" ry="12" fill="{shadow}"/>
<g transform="translate(130 0)">{botol}</g><g transform="translate(391 0)">{bantal}</g>{ban(260,190,110)}{ban(525,190,110)}</svg>'''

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
SOFT_SELLING = True   # Sabtu 19 Des 2026 (WIB, tanggal tayang): hari jalur B, soft selling di jalur A pagi
RPP_LINE = '<div class="g16"></div><div class="rpp">Menyiapkan materi sistem imun atau P3K? <b>Komentar RPP</b>, saya kirim link preview gratis generator RPP & soal HOTS buatan saya lewat DM.</div>' if SOFT_SELLING else ''

# ===== Imunoglobulin E / Si Alarm yang Salah Sasaran (thread Threads 13 Des 2026, anafilaksis) =====
A = []
A.append(page(1, f'''
<div class="title">Murid yang {hl("bibirnya bengkak dan sesak")} setelah jajan kue kacang bukan masuk angin atau “kaget”.</div>
<div class="g40"></div>
<div class="lead red" style="font-weight:700">Jangan cuma dioles minyak kayu putih lalu disuruh tiduran di UKS sendirian.</div>
<div class="grow"></div>
<div style="display:flex;justify-content:center">{ban_pair(840,372)}</div>
<div class="grow" style="max-height:60px"></div>''', SWIPE_A))
A.append(page(2, f'''
<div class="label">Namaku Imunoglobulin E.<br>Julukanku Si Alarm yang Salah Sasaran.</div>
<div class="g24"></div>
<div class="display" style="font-size:84px">Kamu mengira ini masuk angin.</div>
<div class="g24"></div>
<div class="title">{hl("Aku sedang membunyikan alarm.")}</div>
<div class="g40"></div>
<div class="text">Aku antibodi. Tugas asliku melawan parasit. Tapi pada sebagian anak, aku keliru menandai protein makanan, misalnya kacang, sebagai musuh.</div>
<div class="grow"></div>
<div class="row">{mascot(240, e_worried())}<div class="small" style="max-width:440px">Lima menit setelah kue kacang dari kantin: bibir bengkak, kulit bentol, mulai batuk.</div></div>'''))
A.append(page(3, f'''
<div class="display" style="font-size:80px">Kenapa minyak kayu putih {hl("tidak cukup?")}</div>
<div class="g56"></div>
<div class="item"><div class="label">Alarmku berbunyi di seluruh tubuh</div><div class="text">Sel mast yang kutandai melepaskan histamin. Pembuluh darah melebar, cairan merembes, saluran napas menyempit.</div></div>
<div class="g32"></div><div class="rule"></div><div class="g32"></div>
<div class="item"><div class="label">Bisa memburuk dalam hitungan menit</div><div class="text">Suara serak, napas berbunyi, lemas, tekanan darah bisa turun, kadang dalam belasan menit. Minyak kayu putih hanya menghangatkan kulit.</div></div>
<div class="grow" style="min-height:48px"></div>
<div class="lead red" style="font-weight:700">Ini darurat, bukan masuk angin.</div>'''))
A.append(page(4, f'''
<div class="display">Wahai {hl("guru:")}</div>
<div class="g56"></div>
<div class="steps" style="gap:40px">
<div class="step"><div class="num">1</div><div class="text"><b>Bentol, bibir atau wajah bengkak, sesak atau muntah setelah makan:</b> darurat. Jangan tinggalkan murid sendirian.</div></div>
<div class="step"><div class="num">2</div><div class="text"><b>Bila sesak, biarkan duduk; bila lemas,</b> baringkan dengan kaki ditinggikan. Hubungi layanan darurat dan orang tua.</div></div>
<div class="step"><div class="num">3</div><div class="text"><b>Catat alergi makanan</b> tiap murid di data kelas dan kantin.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, e_calm())}<div class="bubble">Temani dia,<br>jangan ditinggal.</div></div>'''))
A.append(page(5, f'''
<div class="display" style="font-size:88px">Untuk {hl("Ayah dan Bunda:")}</div>
<div class="g56"></div>
<div class="steps" style="gap:36px">
<div class="bul"><div class="dot"></div><div class="text">Beri tahu wali kelas secara tertulis bila anak pernah alergi makanan.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Minta dokter membuat rencana tindakan alergi; bawa obat darurat bila diresepkan.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Ke IGD segera bila anak sesak, suaranya berubah, lemas, atau bengkak cepat setelah makan, bahkan bila gejala tampak mereda.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, e_worried())}<div class="bubble">Kabari<br>wali kelasnya.</div></div>'''))
S6 = ''   # teks penutup pendek, ukuran normal muat
T6 = 'style="font-size:58px"'
A.append(page(6, f'''
<div class="lead" {S6}>Aku tidak bermaksud mencelakai. Aku hanya penjaga yang terlalu waspada.</div>
<div class="g40"></div>
<div class="title" {T6}>Yang menyelamatkan anak itu {hl("orang dewasa yang tahu ini bukan masuk angin.")}</div>
<div class="g24"></div>
<div class="lead red" style="font-weight:700">Salam, Imunoglobulin E.</div>
<div class="grow"></div>
<div class="row" style="gap:20px"><div class="card" style="flex:1"><div class="lead" style="font-weight:800;font-size:40px;line-height:1.2">Simpan, kirim ke guru piket dan wali kelas, lalu follow untuk mitos berikutnya.</div>{RPP_LINE}</div>{mascot(170, e_happy())}</div>''',
'<div class="note">Ceritanya fiksi; antibodi tidak bisa bicara. Yang nyata: alergi kacang termasuk pemicu anafilaksis tersering pada anak, dan obat utamanya epinefrin dari tenaga kesehatan atau auto-injector bila diresepkan. Tidak semua reaksi alergi berupa anafilaksis. Ini bukan pengganti pelatihan P3K.</div>', bottom=240))


os.makedirs(OUT, exist_ok=True)
for i, s in enumerate(A, 1): open(os.path.join(OUT, f"s{i}.html"), "w").write(s)
