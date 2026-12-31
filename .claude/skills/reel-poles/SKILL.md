---
name: reel-poles
description: >-
  Standar poles semua Reel 8-bit @ipadevpro: gerak, tempo, efek suara CC0, area aman,
  dan pemeriksaan akhir. Baca sebelum membuat atau memperbaiki Reel personifikasi,
  sains, atau balapan.
---

# reel-poles
Disarikan 31 Des 2026 dari panduan OpenMontage (github.com/OpenMontageInc/OpenMontage: short-form, sound-design, animation-pipeline, reviewer), ditulis ulang untuk mesin kita. Lisensinya AGPL-3.0 dan repo ini publik: JANGAN menyalin kode atau teksnya ke sini. Pipeline-nya sendiri (API gambar/video berbayar) tidak dipakai.

## Gambar
- Frame 0 sudah bergerak dan sudah ada judulnya. Tidak ada pembuka kosong.
- Gambar berubah tiap 1-3 detik. Adegan lebih dari 3 detik dipecah: dekat(), chip baru, atau kejadian baru.
- Gerak penting: ancang-ancang kecil, lewat sedikit, lalu diam (pantul()). Mendarat = gepeng sebentar. Jangan gerak linear.
- Kejadian besar: kilas putih 2 frame + guncang + bintang(), semuanya di ketukan musik.
- Akhir menyambung ke frame pertama (sambung(); otomatis di Lomba dan Sains).
- Area aman Instagram (1080x1920): kosongkan 210 px atas, 310 px bawah, 84 px kanan. Di kisi 180x320: teks penting y 35-268, x sampai 166 (kecuali pita judul).
- Maks 2 baris judul, tampil minimal 1,5 detik.

## Suara
- MUSIK WAJIB BEDA TIAP EPISODE (keluhan Devi, 31 Des 2026: "ko musiknya sama semua"). Jangan memakai selesai() bawaan musik8 (satu aransemen EDM, hanya nadanya digeser). Pakai template/reel8bit/gaya.py: `from gaya import selesai; selesai(__file__, 'koplo')`. Gaya: koplo, sirkus, synthwave, laut, funk, tegang, kotakmusik, rock, mars, surf, gamelan, chacha, ska. Pilih yang cocok dengan topiknya dan belum dipakai di 6 episode terakhir (lihat "musik" di antrean-8bit.json). Bila semua sudah terpakai, tulis gaya baru di G (drum, bas, iringan, dan 8 birama melodi baru), lalu `python3 gaya.py`: kemiripan irama dengan gaya lain di bawah 0,8.
- sirkus, mars, dan ska agak mirip: jangan berurutan. Hindari ting() bernada di akhir; bisa bentrok dengan tangga nadanya.
- Efek dari template/sfx (57 efek CC0) lewat template/reel8bit/sfx.py: efek('petir', detik, volume, nada). Efek otomatis mulai 15 ms sebelum gambar.
- Tiap kejadian yang terlihat punya suara; tiap ganti adegan 'wus2' pelan.
- Menambah efek: hanya CC0 atau domain publik yang jelas, catat di template/sfx/LISENSI.md. Sumber siap pakai: github.com/Robj1925/free-sfx-library. JANGAN mengambil dari YouTube: lisensi standar YouTube Audio Library hanya untuk video YouTube, dan unggahan "free sfx" sering tidak jelas pemiliknya.
- Target -14 sampai -11 LUFS, true peak di bawah -1 dBTP.

## Mesin per seri
| Seri | Mesin | Contoh |
|---|---|---|
| personifikasi | 3D Blender: template/reel8bit (dunia, alat, komposit) | reels/src8/pacet, knalpot, lipan, raksa |
| sains | 2D: template/balap8bit/sains.py, adegan.py + musik.py, tanpa Blender dan tanpa teks.py | reels/src8/baterai, pemutih, soda, botol-beku |
| balap | 2D: template/balap8bit/lomba.py, arena.py + musik.py | reels/src8/balap-tubuh, balap-surya, balap-laut |
Render 3D lebih cepat dengan skala .5 dan 12 sampel (hasil akhirnya hanya 135 piksel lebar):
    export MESIN=$PWD/template/reel8bit; for i in 0 1 2 3; do $HOME/.cache/bpy8/bin/python E/adegan.py E/3d .5 12 $i/4 & done; wait

## Pemeriksaan (maks 2 putaran perbaikan)
1. Lembar frame tiap 1 detik dari video jadi, LIHAT. Tiap temuan: sebut detiknya, benda apa, dan perbaikannya. Bila satu cacat ditemukan, cari cacat sejenis di adegan lain.
2. Benda dikenali tanpa teks? Ada yang keluar layar, tertutup judul, atau meleset dari tangan?
3. Tiap kalimat layar dan caption ada di sumber.md. Hiasan latar juga benar secara sains.
4. Beda jelas dari dua episode sebelumnya: warna, suasana musik, dan bendanya.
