---
name: ig-ipadevpro
description: >-
  Aturan Instagram khusus @ipadevpro (Bahasa Indonesia). Pakai SEBELUM menulis
  carousel, caption, hook, atau Reel untuk @ipadevpro, dan saat menilai kenapa
  views turun. Menyesuaikan paket ig-* dengan data akun ini.
---

# ig-ipadevpro

Paket ig-* (github.com/Jakeschincariol/instagram-agent-skill, commit d03c56b, MIT) adalah pengetahuan umum.
Bila bertentangan, urutannya: PIPELINE.md, lalu file ini, lalu skill ig-*.
`hookscore.py`, `caption.py`, dan `detect.py` hanya paham Bahasa Inggris: jangan pakai skornya untuk teks Indonesia.
Pakai alat ini:

    python3 .claude/skills/ig-ipadevpro/cek_ig.py --hook "Judul slide 1" --caption caption.txt [--platform fb]

Perbaiki semua GAGAL. PERIKSA boleh dilewati dengan alasan.

## Bukti dari akun ini (carousel A/A2, 4 Nov sampai 24 Des 2026, n=77)
- Kalimat pertama berbentuk tanya: median 5.726 views, 3,4x biasa (n=9). Pernyataan: 1.822 views, 1,25x (n=68).
  Sampel tanya kecil dan topiknya memang lebih darurat, jadi ini hipotesis kuat, bukan kepastian.
- Kalimat pertama 1-12 kata dan 13-20 kata hampir sama; di atas 20 kata turun ke 1,05x (n=6).
- Yang meledak banyak DIKIRIM: Torsio 5.171 shares, palang peninggi 1.842, kotoran telinga 1.807.
- Yang meledak dikenali semua orang tua: duri ikan, kotoran telinga, tinggi badan, haid, bau ketiak. Penyakit langka jarang.

## Skill mana untuk apa
- ig-carousel dan ig-caption: tiap carousel. ig-human: baca ulang kalimat yang terasa kaku.
- ig-audit: tiap Senin. ig-viral: sebulan sekali, hanya bersama Devi (butuh browser). ig-plan: tiap Minggu.
- ig-reel, ig-story, ig-comment, ig-reply, ig-dm, ig-profile, ig-repurpose: hanya saat Devi meminta.
