---
name: carousel-8bit
description: >-
  Membuat carousel Instagram 8-bit (pixel art, 6 slide 1080x1350) untuk @ipadevpro
  dari thread Threads yang viral. Pakai saat diminta membuat carousel 8-bit/pixel,
  atau saat tugas terjadwal carousel harian berjalan.
---

# carousel-8bit

6 slide 1080x1350, satu keluarga dengan reel-8bit: adegan 3D Blender dirender kecil, lalu dijadikan pixel art kisi 180x225 (1 piksel = 6x6), dengan pita judul dan kotak dialog gelap ala game.
Contoh lengkap yang disetujui Devi: 2026-12-30-lipatan-leher/ (src/adegan.py, src/teks.py, src/caption-ig.txt). BACA ketiganya dan LIHAT slide1-6.jpg dulu, lalu tiru polanya.
Mesin: template/carousel8bit/ (dunia_c.py = 3D, kompos.py = piksel + teks, render.sh), memakai template/reel8bit/. Jangan mengubah mesin untuk satu episode.
Baca juga ig-ipadevpro, ig-carousel, ig-caption, dan "Aturan jangkauan v3" di PIPELINE.md.

DITOLAK Devi, jangan dipakai lagi: kertas krem/cokelat (template/faring, buku, tips), kartu krem, ilustrasi vektor datar dengan blok warna, foto stok. Hasil akhir harus terlihat piksel, bukan render 3D halus: jangan pernah mengirim gambar dari folder 3d/.

## 1. Topik: dari thread Threads yang viral
Sumber: Tebar get_post_performance akun Threads (days 14, lalu 30), urut "kali lipat views biasa", minimal 5x. Di antara yang lolos, utamakan yang paling banyak DIBAGIKAN. Topik bayi dan balita boleh.
Lewati topik yang ada di log.json, folder repo ini, reels/antrean-8bit.json, atau reels/antrean.json. Bila tidak ada yang 5x, ambil yang tertinggi yang belum dipakai dan sebutkan di laporan.
Harus punya: situasi yang langsung dikenali, satu tindakan keliru yang umum, dan BENDA atau tokoh yang bisa digambar. Hindari gambar alat kelamin, luka terbuka, darah, anak kesakitan.
Baca thread PENUH (get_post dengan platform post id + account_id). Fakta hanya dari sana. Kalimat bersyarat ("bisa", "sebagian") tetap bersyarat.

## 2. Alur 6 slide
| Slide | Isi |
|---|---|
| 1 | Situasi? + kotak merah "JANGAN X!", gambar tindakan kelirunya dengan tanda X |
| 2 | Kenapa: tokoh penyebabnya (organ, kuman, zat) sebagai karakter; harus dipahami tanpa slide 1 |
| 3 | Hal-hal yang dihindari, atau akibatnya |
| 4 | Yang benar, 2-4 langkah |
| 5 | Kapan ke bidan/dokter (topik kesehatan), atau aturan kunci kedua |
| 6 | Penutup hangat + "Kirim ke ..." |
Hook maks 12 kata. Tanda bahaya tidak boleh dipotong demi ringkas; bila tidak muat, tulis lengkap di caption.

## 3. Membuat
Folder: YYYY-MM-DD-slug/src/ (tanggal TAYANG) berisi adegan.py, teks.py, caption-ig.txt.
- adegan.py: `from dunia_c import *`; dinding('n', warna) atau grup('n') sebelum membuat benda slide n; pose(g) mengatur view() dan mengembalikan titik 3D untuk tanda X; akhiri potret(pose).
  Alat tambahan: gabung (bola-bola menyatu jadi bentuk organik, warna per titik), bayi(g, ruam, baju, senang, angkat), kuman, bedak, telon, sabun, awan, bintang, hati. Dari mesin reel: mat, metal, sph, box, cyl, lathe, tube, mesh, mascot, tangan, ubin.
- Buat benda dan tokoh yang cocok dengan topiknya; bayi hanya untuk topik bayi/balita. Anak lebih besar: ubah proporsi lewat gabung.
- Daerah terlihat: y 55-150 dari kisi 225 (atas tertutup judul, bawah tertutup kotak dialog). Tokoh utama mengisi sekitar setengah lebar.
- Warna benda harus beda dengan kulit dan latar; baju jangan merah/oranye (terlihat seperti ruam). Warna dinding tiap slide berbeda.
- teks.py: judul KAPITAL maks 16 huruf per baris; isi maks 4 baris, sekitar 26 huruf per baris (kompos.py berhenti dengan "KEPANJANGAN" bila lebih); *kata* = sorot kuning, 1-3 per slide. Tanpa emoji, panah, em dash.
- Hal yang aslinya tak terlihat (kuman, uap) boleh digambar, tetapi sebutkan di caption bahwa itu ilustrasi.

## 3b. Poles gambar (sudah otomatis di mesin)
Semua teknik dikerjakan SEBELUM gambar dijadikan piksel, jadi hasilnya tetap pixel art. Otomatis: soft shadow, ambient occlusion di celah, pantulan dan cahaya HDRI langit, kulit tembus cahaya, bloom, color grade, vinyet, debu melayang.
Yang dipilih per episode:
- foto(benda, 'papan'|'batu'|'keramik'|'kayu'|'granit', ukuran): tekstur foto + normal + roughness + AO map. Warnanya tetap mengikuti bahan. Pakai untuk bidang besar (dinding, meja, lantai) dengan ukuran 3-5; JANGAN untuk wajah, tokoh, atau benda kecil (jadi kotor di kisi piksel). ubin() sudah memakai granit; dinding('n', warna, tekstur, ukuran) memakai papan. Ganti teksturnya sesuai tempat: keramik untuk kamar mandi, batu untuk luar rumah, kayu untuk kelas.
- import dunia; dunia.LANGIT = 'sunset' (bawaan), 'studio', 'night', 'forest', 'city', 'interior', 'courtyard', 'sunrise', atau None.
Bila benda jadi pucat atau logam jadi putih rata, cahayanya berlebih: turunkan emit bahan, jangan menambah lampu.

## 4. Render dan cek
    R=template/carousel8bit/render.sh; E=<folder>/src
    bash $R $E siap            # pasang Blender (sekali per mesin, sekitar 1 menit)
    bash $R $E 3d              # semua slide, sekitar 1-2 menit; "3 6" untuk sebagian
    bash $R $E gambar          # slide1-6.jpg + src/lembar.png
Lihat lembar.png DAN tiap slideN.jpg dengan Read. Harus: benda dikenali tanpa teks, tidak ada yang terpotong atau tertutup, X tepat di bendanya, terlihat piksel, dinding tidak kosong menganggur. Perbaiki sampai layak.
Caption: python3 .claude/skills/ig-ipadevpro/cek_ig.py --hook "..." --caption $E/caption-ig.txt
