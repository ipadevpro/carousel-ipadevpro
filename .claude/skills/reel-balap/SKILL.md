---
name: reel-balap
description: >-
  Membuat Reel "Bulan lahirmu = jagoanmu": balapan 12 pelari pixel art per bulan
  lahir lewat rintangan sains, 28 detik, untuk @ipadevpro. Pakai saat diminta
  Reel balapan/stickman race 8-bit, atau saat giliran seri balapan di jadwal.
---

# reel-balap (seri 3)
Ide dari format balapan stickman per bulan lahir yang ditunjukkan Devi (31 Des 2026), dengan gambar dan karakter sendiri. Jangan meniru aset, arena, atau nama akun lain.
Contoh lengkap: reels/src8/balap-tubuh/ (arena.py, musik.py, sumber.md, caption-ig.txt). BACA dulu, juga .claude/skills/reel-poles/SKILL.md. balap-lab adalah versi pertama tanpa mesin generik.
Mesin generik: template/balap8bit/lomba.py: cukup isi UNDI dan 5 ruang; animasi keluar yang tersedia: amblas, meleleh, larut, serap, kering, batuk, pental, beku, sengat, hilang, telan, gepeng. Efek suara dasar: arena.L.suara(efek, ting).
Mesin dasar: template/balap8bit/balap.py (pelari, papan 12 bulan, judul, chip, video). 2D langsung di kisi 180x320, tanpa Blender; render sekitar 10 detik.

## Alur (28 detik, ikuti ketukan musik)
0-4.8 barisan 12 bulan + hitung mundur | 4.8 GO, rintangan 1 | 8.45 rintangan 2 | 12.3 DROP, rintangan 3 paling dramatis | 16.05 rintangan 4 | 19.8 rintangan 5 dengan kejutan di akhir | 25.42 podium + pertanyaan.
Keluar bertahap: 12, 9, 6, 4, 3, lalu 1 pemenang.

## Aturan
- Arena BARU tiap episode (mis. dalam tubuh, dasar laut, tata surya, dapur, gunung api). Rintangan jangan diulang dari 3 episode terakhir.
- Tiap rintangan = satu prinsip sains nyata yang MENENTUKAN siapa keluar, dengan judul maks 21 huruf per baris. Bila bisa, beri petunjuk yang terlihat sejak awal (mis. helm besi).
- Urutan keluar WAJIB diundi dengan random.SystemRandom dan dicatat di UNDI. Jangan memilih pemenang. Caption menyebut undiannya, tanpa membocorkan pemenang.
- Fakta: tiap klaim dicek ke 2 sumber tepercaya, catat di sumber.md. Hiasan latar juga harus benar (mis. tidak ada fosil di Bulan).
- Pelari keluar dengan lucu: amblas, tersangkut, hangus kartun. Tanpa darah atau luka. Rintangan yang berbahaya di dunia nyata diberi "Jangan ditiru" di caption dan cara amannya.
- Ajakan utama seri ini: tulis bulan lahir di komentar.
- Benda penting di y 107-226 (sesudah dunia digeser 20 piksel); di bawah y 250 tertutup tombol Instagram.

## Perintah (di folder episode)
    python3 arena.py cek "0.3 5 8 10 13 14.3 17 20 23 26"   # cek.png, LIHAT dengan Read
    python3 musik.py && python3 arena.py video                # musik.wav lalu video.mp4
Detik efek di musik.py harus cocok dengan KELUAR yang dicetak arena.py. Cek akhir sama dengan reel-8bit bagian 4 (lembar frame, 28 detik, -14 sampai -11 LUFS). Terbit sama dengan reel-8bit bagian 5, nama berkas reels/8bit-balap-<arena>.mp4.
