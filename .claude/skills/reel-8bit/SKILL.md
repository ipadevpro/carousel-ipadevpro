---
name: reel-8bit
description: >-
  Membuat Reel 8-bit (pixel art) 28 detik bermusik chiptune untuk @ipadevpro,
  tanpa narasi suara. Pakai saat diminta membuat Reel 8-bit/pixel, atau saat
  tugas terjadwal Reel 8-bit berjalan.
---

# reel-8bit

1080x1920, 30 fps, tepat 28 detik, tanpa voiceover (tidak memakai kredit). Adegan 3D Blender dirender kecil, lalu dijadikan pixel art kisi 135x240 (1 piksel = 8x8).
Contoh lengkap yang disukai Devi: reels/src8/raksa/ (adegan.py, teks.py, musik.py). BACA ketiganya dulu, lalu tiru polanya.
Mesin: template/reel8bit/ (dunia.py = 3D, komposit.py = piksel + teks, musik8.py = musik, render.sh). Jangan mengubah mesin untuk satu episode.
Baca juga .claude/skills/ig-ipadevpro/SKILL.md dan .claude/skills/ig-reel/SKILL.md.

## 1. Topik
Kandidat = carousel IG (get_post_performance days 60) dan thread (days 30) yang minimal 5x views biasa. Harus lolos "Aturan jangkauan v3" di PIPELINE.md: situasi langsung dikenali, ada satu tindakan keliru yang umum, orang ingin mengirimnya.
Lewati topik yang ada di reels/antrean-8bit.json, reels/antrean.json, atau tabel Reels results.md. Pilih yang punya BENDA jelas dan perubahan yang bisa dilihat (pecah, menyebar, tersangkut, membengkak). Hindari 3D alat kelamin, luka terbuka, anak terluka.
Fakta HANYA dari thread/carousel sumbernya. Tanpa klaim, angka, atau saran medis baru. Kalimat yang di sumbernya bersyarat tetap bersyarat di caption.

## 2. Alur dan waktu (potong adegan TEPAT di ketukan musik)
| Detik | Isi |
|---|---|
| 0-4.8 | Hook: kejadian langsung di detik 0, "SITUASI?" lalu chip "JANGAN X!" |
| 4.8-9.9 | Akibat kalau X dilakukan |
| 9.9-12.3 | Tokohnya muncul (maskot berwajah) |
| 12.3-16.05 | DROP: bahaya atau alasan sebenarnya, warna berubah (mood) |
| 16.05-17.93, 17.93-19.8 | Dua kesalahan lain, dicoret X |
| 19.8-21.68, 21.68-24 | Dua langkah yang benar |
| 24-25.42 | Langkah terakhir atau kapan ke dokter |
| 25.42-28 | "KIRIM KE ..." + maskot |
Bila topiknya kesehatan, tanda kapan ke dokter wajib ada di layar atau caption.
Jumlah adegan boleh lebih sedikit; batasnya tetap di detik-detik itu.

## 3. Membuat episode
    mkdir -p reels/src8/<kode>    # lalu tulis adegan.py, teks.py, musik.py
- adegan.py: `from dunia import *`; ubin() bila perlu lantai; grup('A') sebelum membuat benda tiap adegan; nama(t) dan pose(t, g); akhiri jalan(pose, nama). Semua gerak fungsi dari t. Alat: mat, metal, sph, box, cyl, lathe, tube, mesh, empty, bead, mascot, kedip, tangan, light, view(posisi, tujuan, lensa), mood(k). Benda animasi cukup diberi location/rotation/scale di pose.
- teks.py: `from komposit import *`; SHOT, hud(im, t), dan bila perlu efek (vapor), tempel (label yang harus terbaca), GUNCANG.
- musik.py: `from musik8 import *`; efek dengan add(fx, detik, tone/noise) dan ting; akhiri selesai(__file__, 'terang' atau 'gelap', geser). Ganti suasana atau geser (-3 sampai 3) dari episode sebelumnya.

Supaya benar-benar terbaca di 135x240:
- Satu benda utama per adegan, lebar sekitar sepertiga layar atau lebih, bentuk sederhana, warna beda terang dengan latarnya. Benda putih jangan di atas latar putih.
- Benda penting di y 62-180 (kisi 240); y 30-60 untuk judul; di bawah y 185 tertutup tombol Instagram.
- Teks kapital, maks 15 huruf per baris, judul 2 baris, maks 1-2 chip per adegan. Tanpa emoji dan tanda panah.
- Tulisan pada benda 3D tidak terbaca: gambar lewat tempel().
- Hal yang aslinya tak terlihat (uap, kuman) boleh digambar, tetapi katakan di layar atau caption bahwa itu ilustrasi.

## 3b. Poles gambar (sudah otomatis di mesin)
Semua teknik dikerjakan SEBELUM gambar dijadikan piksel, jadi hasilnya tetap pixel art. Otomatis: soft shadow, ambient occlusion di celah, pantulan dan cahaya HDRI langit, kulit tembus cahaya, bloom, color grade, vinyet, debu melayang, motion blur untuk benda dan kamera yang bergerak cepat (matikan dengan dunia.BLUR = False).
Yang dipilih per episode:
- foto(benda, 'papan'|'batu'|'keramik'|'kayu'|'granit', ukuran): tekstur foto + normal + roughness + AO map. Warnanya tetap mengikuti bahan. Pakai untuk bidang besar (dinding, meja, lantai) dengan ukuran 3-5; JANGAN untuk wajah, tokoh, atau benda kecil (jadi kotor di kisi piksel). ubin() sudah memakai granit.
- import dunia; dunia.LANGIT = 'sunset' (bawaan), 'studio', 'night', 'forest', 'city', 'interior', 'courtyard', 'sunrise', atau None.
Bila benda jadi pucat atau logam jadi putih rata, cahayanya berlebih: turunkan emit bahan, jangan menambah lampu.
- DEBU = 0 di teks.py mematikan debu (mis. adegan di dalam air).

## 4. Render dan cek
    R=template/reel8bit/render.sh; E=reels/src8/<kode>
    bash $R $E siap                               # pasang Blender (sekitar 1 GB, sekali per mesin)
    bash $R $E cek3d "0.3,2,3.6,6.3,9.3,11,14.8,17.2,18.9,20.7,23,25,26.5"   # lihat PNG di cek3d/ dengan Read
    bash $R $E 3d                                 # 420 frame, sekitar 15-20 menit: jalankan di LATAR; bisa dilanjutkan bila terputus
    bash $R $E cek "0 0.7 3.6 6.3 9.3 11 14.8"    # hasil piksel + teks di cek.png, LIHAT dengan Read
    bash $R $E video                              # musik + video.mp4, sekitar 30 detik
Bila adegan.py diubah sesudah render, hapus dulu frame adegan itu di 3d/ (nomor = detik x 15), karena frame yang sudah ada dilewati.
Cek akhir: buat lembar frame dari video.mp4 tiap 2 detik dan LIHAT. Benda dikenali tanpa teks, teks tidak terpotong, tidak ada frame kosong, 28 detik, 1080x1920, ada audio, loudness -14 sampai -11 LUFS, true peak di bawah -1 dBTP.

## 5. Terbit
Salin video.mp4 ke reels/8bit-<kode>.mp4, commit, push. Caption di src8/<kode>/caption-ig.txt, lolos cek_ig.py. Tidak ada narasi AI, jadi jangan menulis kalimat itu.
Catat di reels/antrean-8bit.json.

Bila alat Tebar tidak ada (cari dulu dengan ToolSearch "Tebar"): jangan membuat video baru dan jangan memakai Buffer. Laporkan di kalimat pertama bahwa konektor Tebar (dan repo ini) perlu ditambahkan Devi di halaman tugas terjadwal, lalu berhenti.
Bila ada entri berstatus "siap" di antrean-8bit.json, jadwalkan itu dulu sebelum membuat yang baru.
