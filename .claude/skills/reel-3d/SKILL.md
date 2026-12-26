---
name: reel-3d
description: >-
  Membuat Reel 3D three.js bervoiceover ElevenLabs untuk @ipadevpro dari thread
  atau carousel yang sudah viral. Pakai saat diminta membuat Reel, video 3D,
  atau saat tugas terjadwal Reel berjalan.
---

# reel-3d

Seri "Jangan Dulu!": 30-45 detik, 1080x1920, 30 fps. Contoh lengkap: reels/src/telinga/ (adegan.js + kata.json).
Mesin: template/reel/kit.js (kertas, judul, subtitle per kata, catatan, kamera, wajah maskot) dan template/reel/render.js.
Baca juga .claude/skills/ig-reel/SKILL.md (bentuk naskah) dan .claude/skills/ig-ipadevpro/SKILL.md (bukti akun ini). hookscore.py dan beats.py hanya paham Inggris.

## 1. Topik
Kandidat = carousel IG (get_post_performance days 60) dan thread (days 30) yang minimal 5x views biasa. Lewati yang sudah ada di reels/antrean.json atau tabel Reels di results.md. Urutkan dengan: (a) shares, (b) dikenali semua orang tua/guru, (c) ada sesuatu di DALAM tubuh/benda yang bisa dibelah atau digerakkan dalam 3D. Hindari 3D alat kelamin, luka terbuka, dan anak yang terluka. Topik bayi boleh bila viral.
Fakta hanya dari thread/carousel sumbernya. Tanpa klaim medis baru, dosis baru, angka baru.

## 2. Naskah (75-95 kata)
0-3 dtk: "Situasi? Jangan X!" Lalu: kenapa keliru, apa yang terjadi di dalam, apa yang benar, kapan ke dokter (bila topik kesehatan), satu ajakan kirim. Bahasa lisan, kalimat pendek. Tanpa salam, tanpa "di video ini". Pakai kata yang diucapkan orang; hindari singkatan dan angka simbol.

## 3. Voiceover
creative_generate_speech: model eleven_v4, voice_id eESTQeTcGUli0jYysKtx (Senandika), generations_count 1. Memakai kredit (sekitar 600 per Reel): JANGAN menjalankan ulang untuk mencoba lagi. Simpan flow_id dan session_id di antrean.json. Tunggu dengan creative_get_flow_run_status sampai completed (bisa 1-2 menit); hasilnya memuat `words` (waktu tiap kata) dan tautan audio.
- Tulis words (type word) ke kata.json: [{"text","start","end"}].
- Unduh tautan audio dengan curl ke reels/src/<kode>/vo.mp3. Butuh domain elevenlabsusercontent.com diizinkan. Tautan kedaluwarsa: panggil creative_get_flow_run_status lagi dengan flow_id + session_id yang sama (gratis).
- Bila curl ditolak (403/000): jangan cari jalan memutar. Selesaikan video bisu, set status "menunggu audio", dan beri tahu Devi.

## 4. Adegan 3D
Salin adegan.js contoh. Semua gerak fungsi dari t; tanpa Math.random, Date, atau requestAnimationFrame (pakai acak(seed)).
- Kunci gerak ke detik kata di kata.json: benda bergerak saat katanya diucapkan. Gambar berubah paling lama tiap 4 detik.
- Satu benda utama dibuat dari bentuk sederhana yang langsung dikenali, satu maskot dengan wajah(), satu belahan/tembus pandang yang memperlihatkan bagian dalam.
- Detik 0 sudah bergerak dan sudah menunjukkan bendanya.
- Zona aman: isi penting x 110-850, y 230-1440. Benda 3D di y 540-1290. Kamera fov 26-30, jarak 24-35.
- Tanpa huruf panah atau emoji (font tidak punya). Judul maks 8 kata, catatan maks 4 kata.

## 5. Render dan cek
    (cd template/reel && npm i --silent)
    node template/reel/render.js reels/src/<kode> cek 0.4,2.3,5,...     # 12-14 momen, LIHAT dengan Read
    node template/reel/render.js reels/src/<kode> video 30               # sekitar 3 menit; bisu.mp4, dan video.mp4 bila vo.mp3 ada
Jalankan render penuh di latar atau dengan timeout 600000. Cek: benda dikenali tanpa suara, tidak menabrak judul/subtitle, tidak ada bagian terpotong atau tembus, wajah menghadap kamera, durasi video = audio + 0,6 dtk, ada trek audio, loudness sekitar -14 LUFS (ffmpeg ebur128). Lihat juga frame 0 (sampul).

## 6. Terbit
Salin ke reels/jd-<kode>.mp4, commit, push. Caption lolos cek_ig.py; baris terakhir sebelum hashtag: "Narasi suara dibuat dengan AI." Catat di reels/antrean.json.
