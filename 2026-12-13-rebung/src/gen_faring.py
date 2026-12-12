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

# ---------- ilustrasi: Taksifilin / Si Penjaga Tunas Bambu (rebung) ----------
def ban(cx, cy, r):
    a = 0.7071 * r
    return f'<g fill="none" stroke-linecap="round"><circle cx="{cx}" cy="{cy}" r="{r}" stroke="#1B1B1F" stroke-width="30"/><line x1="{cx-a}" y1="{cy-a}" x2="{cx+a}" y2="{cy+a}" stroke="#1B1B1F" stroke-width="30"/><circle cx="{cx}" cy="{cy}" r="{r}" stroke="#B5483A" stroke-width="20"/><line x1="{cx-a}" y1="{cy-a}" x2="{cx+a}" y2="{cy+a}" stroke="#B5483A" stroke-width="20"/></g>'

def _eyes(dy=0, brow=False):
    b = '<path d="M 205 165 L 238 177 M 305 165 L 272 177" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>' if brow else ''
    return f'<circle cx="238" cy="220" r="25" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/><circle cx="278" cy="220" r="25" fill="#FFFDF6" stroke="#1B1B1F" stroke-width="5"/><circle cx="243" cy="{225+dy}" r="10" fill="#1B1B1F"/><circle cx="283" cy="{225+dy}" r="10" fill="#1B1B1F"/><circle cx="246" cy="{221+dy}" r="3" fill="#FFFDF6"/><circle cx="286" cy="{221+dy}" r="3" fill="#FFFDF6"/>{b}'

def e_calm(): return _eyes() + '<path d="M 240 282 Q 258 296 276 282" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'
def e_worried(): return _eyes(2, True) + '<path d="M 240 296 Q 258 278 276 296" fill="none" stroke="#1B1B1F" stroke-width="6" stroke-linecap="round"/>'
def e_happy(): return '<path d="M 218 228 Q 238 200 258 228 M 262 228 Q 282 200 302 228" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/><path d="M 236 276 Q 258 304 282 276" fill="none" stroke="#1B1B1F" stroke-width="7" stroke-linecap="round"/>'

SHOOT = "M 150 22 C 172 70 236 150 240 226 C 242 258 212 270 150 270 C 88 270 58 258 60 226 C 64 150 128 70 150 22 Z"
def body(eyes):
    # rebung: flat 3 nada cokelat muda, outline tinta 7px, bayangan datar
    return f'''<path d="{SHOOT}" fill="#A8763A" transform="translate(9 9)"/>
<path d="{SHOOT}" fill="#E2B872" stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round"/>
<path d="M 150 22 C 132 70 100 120 84 176" fill="none" stroke="#B98C45" stroke-width="9" stroke-linecap="round"/>
<path d="M 150 22 C 170 66 196 104 214 140" fill="none" stroke="#B98C45" stroke-width="9" stroke-linecap="round"/>
<path d="M 104 120 C 110 98 122 80 134 66" fill="none" stroke="#F6E3B4" stroke-width="10" stroke-linecap="round"/>
<path d="M 60 232 C 90 254 210 254 240 232" fill="none" stroke="#C99A55" stroke-width="10" stroke-linecap="round"/>
<g transform="translate(-108 -36)">{eyes}</g>'''

def mascot(size, eyes, shadow="#BCCADA"):
    return f'''<svg width="{size}" height="{size}" viewBox="0 0 300 300" role="img" aria-label="Taksifilin di dalam rebung">
<ellipse cx="150" cy="286" rx="100" ry="12" fill="{shadow}"/>{body(eyes)}</svg>'''

POT = "M 46 150 L 214 150 L 206 258 Q 204 272 190 272 L 70 272 Q 56 272 54 258 Z"
pot = f"""<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"><path d="{POT}" fill="#5E7A93" stroke-width="0" transform="translate(9 9)"/><rect x="18" y="164" width="34" height="20" rx="8" fill="#5E7A93"/><rect x="208" y="164" width="34" height="20" rx="8" fill="#5E7A93"/><path d="{POT}" fill="#9DB4C8"/><path d="M 70 176 L 66 246" fill="none" stroke="#C9D8E4" stroke-width="10"/><path d="M 34 150 Q 130 66 226 150 Z" fill="#7F99B0"/><path d="M 70 132 Q 104 106 140 100" fill="none" stroke="#C9D8E4" stroke-width="9"/><rect x="114" y="76" width="32" height="20" rx="8" fill="#3D4C5A"/></g>"""
BOWL = "M 36 168 L 224 168 Q 214 266 130 266 Q 46 266 36 168 Z"
bowl = f"""<g stroke="#1B1B1F" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"><path d="M 168 168 L 222 84" stroke="#1B1B1F" stroke-width="22"/><path d="M 168 168 L 222 84" stroke="#B98C45" stroke-width="10"/><path d="{BOWL}" fill="#C9BFA6" stroke-width="0" transform="translate(9 9)"/><path d="{BOWL}" fill="#FFFDF6"/><ellipse cx="130" cy="168" rx="94" ry="20" fill="#E8B04A"/><path d="M 66 196 Q 76 232 108 248" fill="none" stroke="#E6DDC6" stroke-width="10"/><path d="M 52 172 Q 60 150 82 158 Q 98 140 118 154" fill="none" stroke="#B5483A" stroke-width="0"/></g>"""

def ban_pair(w=790, h=350, shadow="#BCCADA"):
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 790 350" role="img" aria-label="Panci tertutup dan semangkuk kuah dicoret">
<ellipse cx="260" cy="330" rx="110" ry="12" fill="{shadow}"/><ellipse cx="525" cy="330" rx="110" ry="12" fill="{shadow}"/>
<g transform="translate(130 0)">{pot}</g><g transform="translate(395 0)">{bowl}</g>{ban(260,190,110)}{ban(525,190,110)}</svg>'''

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
SOFT_SELLING = False   # Minggu 13 Des 2026: jalur A tanpa promosi produk (soft selling hanya Selasa, Kamis, Sabtu)
RPP_LINE = ''

# ===== Taksifilin / Si Penjaga Tunas Bambu (thread Threads 7 Des 2026, format PENGUMUMAN) =====
A = []
A.append(page(1, f'''
<div class="title" style="font-size:70px">Rebung segar dari pasar? {hl("Jangan direbus sebentar lalu langsung ditumis.")}</div>
<div class="g40"></div>
<div class="lead red" style="font-weight:700">Dan air rebusan pertamanya jangan dipakai untuk kuah.</div>
<div class="g32"></div>
<div class="small">Rebung segar punya aturan sendiri. Kebanyakan dapur belum tahu.</div>
<div class="grow"></div>
<div style="display:flex;justify-content:center">{ban_pair(790,350)}</div>''', SWIPE_A))
A.append(page(2, f'''
<div class="label">Namaku Taksifilin. Julukanku <span class="nw">Si Penjaga Tunas Bambu.</span></div>
<div class="g24"></div>
<div class="display" style="font-size:84px">Aku tersimpan di rebung.</div>
<div class="g24"></div>
<div class="title">{hl("Saat dipotong dan dikunyah, aku bisa melepaskan sianida.")}</div>
<div class="g40"></div>
<div class="text">Itu caraku melindungi tunas bambu muda dari hewan pemakan. Bukan untuk manusia.</div>
<div class="grow"></div>
<div class="row">{mascot(230, e_calm())}<div class="small" style="max-width:440px">Kamu mengira rebung cukup direbus asal tidak keras. Sering kali aku belum sempat pergi.</div></div>'''))
A.append(page(3, f'''
<div class="display" style="font-size:84px">Kenapa rebus sebentar {hl("keliru?")}</div>
<div class="g56"></div>
<div class="item"><div class="label">Panci tertutup menahanku</div><div class="text">Perebusan singkat dengan tutup rapat membuatku tidak sempat menguap. Sebagian diriku justru larut ke air rebusan.</div></div>
<div class="g32"></div><div class="rule"></div><div class="g32"></div>
<div class="item"><div class="label">Yang tersisa bisa membuat sakit</div><div class="text">Rebung mentah atau setengah matang bisa membuat sebagian orang pusing, mual, muntah, dan lemas. Tubuh anak yang kecil lebih rentan.</div></div>
<div class="grow" style="min-height:48px"></div>
<div class="lead red" style="font-weight:700">Memakai air rebusan pertama untuk kuah itu seperti menuang isi kotak sampah kembali ke dalam masakan.</div>'''))
A.append(page(4, f'''
<div class="display">Wahai {hl("guru:")}</div>
<div class="g56"></div>
<div class="steps">
<div class="step"><div class="num">1</div><div class="text"><b>Jadikan contoh nyata</b> pertahanan kimia tumbuhan: rebung, singkong, dan biji buah tertentu.</div></div>
<div class="step"><div class="num">2</div><div class="text"><b>Ajak murid membandingkan</b> cara masak di rumah dengan alasan ilmiahnya.</div></div>
<div class="step"><div class="num">3</div><div class="text"><b>Tekankan saat praktikum:</b> jangan mencicipi bahan pangan mentah yang belum dikenal.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, e_calm())}<div class="bubble">Aku senjata<br>kimia tumbuhan.</div></div>'''))
A.append(page(5, f'''
<div class="display" style="font-size:88px">Untuk {hl("Ayah dan Bunda:")}</div>
<div class="g56"></div>
<div class="steps" style="gap:36px">
<div class="bul"><div class="dot"></div><div class="text">Rebus rebung segar sampai empuk <b>dengan panci terbuka</b>, buang airnya, baru dimasak.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Jangan biarkan anak mengunyah rebung mentah.</div></div>
<div class="bul"><div class="dot"></div><div class="text">Bila setelah makan rebung muncul pusing berat, muntah terus, sesak, atau sangat lemas, <b>segera ke fasilitas kesehatan</b> dan sebutkan apa yang dimakan.</div></div>
</div>
<div class="grow"></div>
<div class="row">{mascot(200, e_worried())}<div class="bubble">Buka pancinya,<br>buang airnya.</div></div>'''))
A.append(page(6, f'''
<div class="lead">Aku bukan musuhmu. Aku hanya penjaga tunas bambu yang belum selesai bertugas.</div>
<div class="g56"></div>
<div class="title">Beri aku waktu dan {hl("panci yang terbuka")} untuk pergi.</div>
<div class="g24"></div>
<div class="lead red" style="font-weight:700">Salam, Taksifilin.</div>
<div class="grow"></div>
<div class="row" style="gap:20px"><div class="card" style="flex:1"><div class="lead" style="font-weight:800;font-size:40px;line-height:1.2">Simpan, kirim ke guru IPA dan grup orang tua, lalu follow untuk mitos berikutnya.</div>{RPP_LINE}</div>{mascot(170, e_happy())}</div>''',
'<div class="note">Cerita dan dialognya fiksi. Yang nyata: rebung segar mengandung glikosida sianogenik (taksifilin), dan perebusan dengan membuang air menurunkan kadarnya. Keterbatasan: kadarnya berbeda antarjenis bambu, kebanyakan orang yang makan rebung yang dimasak benar tidak keracunan, dan rebung kemasan biasanya sudah diolah.</div>', bottom=286))


os.makedirs(OUT, exist_ok=True)
for i, s in enumerate(A, 1): open(os.path.join(OUT, f"s{i}.html"), "w").write(s)
