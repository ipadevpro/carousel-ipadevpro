# Pipeline harian: 3 carousel Instagram @ipadevpro (dijadwalkan lewat Tebar)

**CAROUSEL INSTAGRAM DIHENTIKAN (permintaan Devi, 31 Des 2026).** Tugas terjadwalnya sudah dihapus; Instagram hanya Reel. Bagian carousel di bawah adalah arsip, jangan membuat carousel kecuali Devi meminta lagi.

## BERLAKU SEJAK 28 DES 2026: satu carousel 8-bit per hari
Atas permintaan Devi, tiga carousel harian bergaya kertas krem (jalur A, A2, B, C) DIHENTIKAN dan diganti SATU carousel 8-bit per hari dari thread Threads yang viral.
- Panduan: .claude/skills/carousel-8bit/SKILL.md. Tayang 06:47 WIB, dibuat sore sebelumnya, hanya ke Instagram @ipadevpro.
- log.json: "track": "8bit", "design": "8bit". Yang tetap berlaku dari file ini: Aset, Aturan jangkauan v3 (kecuali nomor 2 soal template dan nomor 7 soal eksperimen cover), Aturan isi (kecuali palet), dan pencatatan followers.md serta results.md.
- Bagian jalur A/B/C, sistem desain v2, dan kirim ulang ke Facebook di bawah adalah arsip.

## Aset
- PENJADWALAN DAN DATA LEWAT TEBAR (sejak 24 Nov 2026). Buffer kehilangan otorisasi ke Instagram dan Threads: JANGAN memakai Buffer untuk menjadwalkan atau membaca data. Id Buffer lama di log.json dibiarkan apa adanya.
- Akun Tebar: Instagram @ipadevpro af1f1f5a-80e0-4117-8e1d-bb5d0c4572c7; Threads @ipadevpro fec1d1ef-eb77-41b4-9b22-76782bfc615b; Facebook Page Padevi 574ee662-feb7-452e-a2b5-c12c998002e3.
- Repo ini publik. URL gambar untuk Tebar (media_urls): https://raw.githubusercontent.com/ipadevpro/carousel-ipadevpro/main/<folder>/slideN.jpg
- Zona waktu: Asia/Jakarta. Font Inter terpasang lokal (Google Fonts diblokir). Playwright sudah terpasang.

## Aturan jangkauan v3 (berlaku sejak 26 Des 2026; MENGALAHKAN aturan lama di file ini bila bertentangan)
Skill terpasang di .claude/skills/. Baca .claude/skills/ig-ipadevpro/SKILL.md, ig-carousel/SKILL.md, dan ig-caption/SKILL.md dengan Read sebelum menulis. Devi meminta ini karena views menurun.
1. PILIH TOPIK, bukan sekadar views thread tertinggi. Topik A/A2 harus lolos: (a) orang tua atau guru langsung mengenali situasinya dari satu kalimat, (b) ada satu tindakan keliru yang umum dilakukan, (c) orang ingin mengirimnya ke grup orang tua. Penyakit langka yang baru dikenali setelah membaca gejala panjang dilewati, walau views thread lebih besar. Minimal satu dari A/A2 per hari berupa kejadian mendadak di rumah/sekolah (tertelan, terjepit, tersengat, tumpah, muntah, mimisan, terkilir).
2. COVER A/A2: pakai cover() di gen_faring.py. Bentuk "situasi? Jangan X.", total maks 12 kata. Contoh: "Termometer raksa pecah di lantai? Jangan disapu." Tanpa daftar gejala; rincian pindah ke slide 2. Bila larangan pada situasi itu tidak benar secara medis, ganti topik, jangan dipaksakan.
3. ISI: satu gagasan per slide, target maks 25 kata per blok teks. Syarat keselamatan, dosis, dan tanda bahaya TIDAK boleh dipotong demi ringkas. Slide 2 harus tetap dipahami bila muncul tanpa slide 1.
4. SATU AJAKAN UTAMA. A/A2: "Kirim ke grup orang tua di kelasmu." (follow hanya baris kecil). A dengan soft selling: komentar RPP, di caption tanpa ajakan lain selain kirim. B: kirim ke satu guru. C: DM RPP.
5. CAPTION: baris pertama maks 125 karakter dan berupa hook; panjang target maks 1.200 karakter; hashtag maks 5 yang spesifik (batas Instagram). Frasa yang dicari orang ditulis di kalimat biasa.
6. Wajib lolos sebelum dijadwalkan: python3 .claude/skills/ig-ipadevpro/cek_ig.py --hook "..." --caption <folder>/src/caption-ig.txt (caption FB: --platform fb). Simpan caption-ig.txt dan caption-fb.txt di src/.
7. EKSPERIMEN cover v3 (26 Des 2026 sampai 8 Jan 2027). Catat di log.json: "cover": "v3" dan "hook": teks slide 1. Pembanding: A/A2 15-24 Des, median 1,2x views biasa dan 32 follows dari 20 post. Setelah 8 Jan, tulis putusan menang/kalah/belum jelas di results.md dari angka yang sudah matang 48 jam. Jangan mengubah jam tayang selama eksperimen supaya penyebabnya jelas. Ingat libur sekolah ikut menekan views.
8. Setiap Senin, ikuti juga ig-audit untuk ringkasan mingguan.

## Jadwal tayang (Tebar create_post dengan scheduled_at ISO +07:00) · berlaku sejak 15 Nov 2026
- Jalur A (pagi): 06:47 WIB, thread personifikasi dengan views tertinggi yang belum dipakai.
- Jalur A2 (sore): 15:47 WIB, thread personifikasi terbaik berikutnya (format A, template sama).
- Malam 20:13 WIB: Jalur C (tips & trik guru) pada Senin, Rabu, Jumat, Minggu; Jalur B (renungan) pada Selasa, Kamis, Sabtu.
- Soft selling RPP: Jalur C selalu (kartu CTA "DM saya RPP"); Jalur A pagi SOFT_SELLING = True hanya Selasa, Kamis, Sabtu (hari tanpa jalur C). Jalur A2 dan B tanpa promosi produk.
Sebelum membuat post, cek log.json: kalau tanggal+jalur (A, A2, B, C) sudah ada, lewati jalur tersebut.

## Reel terjadwal (pukul 11:00 WIB, dibuat tugas terpisah sehari sebelumnya)
- Rabu dan Minggu: Reel 3D bersuara (.claude/skills/reel-3d, reels/antrean.json).
- Senin, Kamis, Sabtu: Reel 8-bit bermusik (.claude/skills/reel-8bit, reels/antrean-8bit.json). Tiga seri: Senin personifikasi, Kamis balapan bulan lahir (.claude/skills/reel-balap), Sabtu 8-bit sains (ide di reels/topik-sains-8bit.json).

## Jalur A: personifikasi edukasi (konversi thread viral)
- Sumber: Tebar get_post_performance akun Threads fec1d1ef-eb77-41b4-9b22-76782bfc615b (days 14-30, views dan "kali lipat views biasa"), lalu Tebar get_post (platform post id + account_id) untuk isi thread penuh. Pilih format personifikasi (organ/penyakit/benda bercerita, "JANGAN ... DAN JANGAN ...", suara orang pertama) dengan views tertinggi yang belum ada di log.json.
- Gaya: sistem desain v2 (lihat bagian "Sistem desain v2"). Salin template/faring/gen_faring.py ke <folder>/src/, ganti isi daftar A (contoh lengkap: Leptin) dan maskot/ilustrasi bila tokohnya lain (flat 3 nada, outline tinta 7px, bayangan datar #BCCADA). Nama seri tetap "Seri Jangan Dulu" (bar atas). Kartu CTA slide 6 sudah memuat ajakan follow. Set SOFT_SELLING = True hanya untuk jalur A pagi pada Selasa/Kamis/Sabtu (RPP_LINE otomatis masuk ke kartu CTA slide 6).
- Render: python3 gen_faring.py <outdir> lalu node template/render_html.js <outdir> <outdir>
- 6 slide: cover v3 (tanya + Jangan) + ilustrasi dicoret + "Geser untuk tahu kenapa" / tokoh memperkenalkan diri + "kamu mengira... sering kali..." / kenapa keliru / yang benar (3 langkah) / tanda bahaya atau aturan kunci kedua / penutup suara tokoh + ajakan kirim ke grup orang tua + catatan kaki fiksi untuk topik kesehatan.
- Hanya klaim yang ada di thread. Tidak menambah saran medis baru.

## Jalur B: renungan suara langsung, relevan dengan buku "Kelas Ini Tidak Pernah Selesai"
- Topik: ambil topik [ ] berikutnya dari topics-buku.md (boleh menulis topik baru yang setema bila habis), lalu tandai [x] + tanggal.
- TANPA karakter/maskot. Hanya tipografi. TANPA kutipan atau cerita ulang dari buku. TANPA anekdot murid rekaan seolah nyata.
- Gaya: sistem desain v2. Salin template/buku/gen_buku.py (contoh lengkap "Rapor tidak mencatat semuanya"), ganti isi daftar S, jalankan: python3 gen_buku.py <outdir> lalu node template/render_html.js <outdir> <outdir>.
- Slide 5 (puncak emosi) WAJIB halaman kuning penuh: page(5, ..., band=True), tanpa stabilo di halaman itu.
- Alur 6 slide: (1) hook menunjuk pembaca langsung + 1-2 kalimat konteks + "Geser pelan-pelan" / (2) konteks pendek lalu kalimat kunci kapital + penekanan stabilo / (3) edukasi: judul + 2 poin berlabel bata + kalimat penutup / (4) tiga hal kecil yang bisa dicoba / (5) puncak emosi, halaman kuning: satu kalimat display besar + kutipan tebal (tanpa garis merah) / (6) ajakan besok pagi + kalimat penutup menyentuh + kotak CTA "Simpan, lalu kirim ke satu guru yang kamu kenal." dan "Kisah murid ... kutulis di buku Kelas Ini Tidak Pernah Selesai. Info bukunya ada di postingan tersemat di profil." + catatan kaki "Tulisan ini renungan, bukan kisah satu murid tertentu."
- Caption: renungan singkat 3-5 kalimat, tiga hal kecil, ajakan simpan dan kirim, satu kalimat soft selling buku + "info buku di postingan tersemat di profil" (JANGAN tulis "link di bio": link bio sekarang mengarah ke rpp.aiforteacher.id), maks 5 hashtag (mis. #guruindonesia #refleksiguru #walikelas #bukuguru #kelasinitidakpernahselesai).

## Jalur C: tips & trik guru (Senin, Rabu, Jumat, Minggu 20:13)
- Topik: ambil topik [ ] berikutnya dari topics-tips.md, tandai [x] + tanggal.
- Gaya: template/tips/gen_tips.py (contoh lengkap "Murid diam bukan berarti paham"), seri "Trik Kelas". Struktur: hook + janji jumlah trik / tiga slide trik (nomor besar, nama trik, caranya, kartu contoh) / kesalahan yang sering terlewat atau trik bonus / CTA: simpan + coba besok + follow + kartu "DM saya kata RPP".
- Otomatisasi Tebar "DM kata kunci" mengirim link rpp.aiforteacher.id ke yang DM kata RPP, LKPD, atau MODUL (khusus follower; yang belum follow diminta follow dulu). Jangan menyebut kata kunci lain di slide.
- Caption: 2-3 kalimat pengantar, tiga trik dalam satu baris masing-masing, ajakan simpan dan kirim ke rekan guru, "DM saya kata RPP untuk link preview gratis generator RPP, LKPD & soal HOTS", maks 5 hashtag (mis. #tipsguru #modulajar #lkpd #kurikulummerdeka #guruindonesia).
- Isi: praktis, bisa dicoba besok, tanpa angka/penelitian karangan, tanpa anekdot murid rekaan.

## Kirim ulang ke Facebook Page "Padevi" (sejak 15 Nov 2026)
- Setiap carousel yang dijadwalkan ke Instagram lewat Tebar juga dijadwalkan ke Facebook Page lewat Tebar create_post: account_ids ["574ee662-feb7-452e-a2b5-c12c998002e3"], media_urls = 6 URL raw.githubusercontent.com yang sama (urut slide1..6), media_alt_texts sama, scheduled_at = jam tayang IG (+07:00, harus di masa depan).
- Teks: caption IG, tapi di Facebook link bisa diklik, jadi ganti ajakan "komentar/DM RPP" dan "link di bio" dengan link penuh https://rpp.aiforteacher.id/?utm_source=facebook&utm_medium=post (hanya di carousel yang memang memuat soft selling). Hashtag 3-5. Jalur B: "info buku di postingan tersemat" diganti "info buku di Instagram @ipadevpro".
- Bila Tebar gagal untuk Facebook, jangan mengulang berkali-kali dan jangan menghentikan tugas: catat di results.md. Catat id post Tebar di log.json (field fb_post_id).

## Putaran umpan balik harian (Tebar)
- Akun di Tebar: Instagram @ipadevpro af1f1f5a-80e0-4117-8e1d-bb5d0c4572c7; Threads @ipadevpro fec1d1ef-eb77-41b4-9b22-76782bfc615b; Facebook Page Padevi 574ee662-feb7-452e-a2b5-c12c998002e3.
- Setiap hari: get_account_insights (days 7) untuk followers, views, reach, saves, shares, profile_links_taps; get_post_performance (days 14) untuk "kali lipat views biasa" dan follows per post; list_automations untuk statistik otomatisasi RPP (terpicu, terkirim, klik link).
- followers.md: tambah satu baris per hari (tanggal, followers, perubahan, views 7 hari, follows dari post kemarin, klik link otomatisasi).
- KPI utama: follows per 1.000 views per post dan klik link ke rpp.aiforteacher.id. Pilih thread jalur A/A2 yang polanya mirip pemenang (topik, jenis larangan, situasi sekolah/rumah) dan catat pelajarannya di results.md.

## Sistem desain v2 (berlaku sejak 15 Nov 2026, dasar: skill Impeccable)
Prinsip: dunia "buku tulis guru" dipertahankan (kertas bergaris, garis margin bata, lubang, Inter, stabilo, palet sama). Yang dikunci adalah sistemnya.
- Contoh tampilan: template/contoh/jalur-a.jpg, jalur-b.jpg, jalur-c.jpg. Jangan menyimpang dari CSS di gen_faring.py / gen_buku.py / gen_tips.py; yang boleh diubah per slide hanya ukuran .display/.title saat teks terlalu panjang.
- Bingkai: konten mulai x=176, kanan 88; judul selalu mulai di y=184 (top-aligned, TIDAK dipusatkan vertikal). Footer geser/catatan di bawah.
- Enam peran tipe saja: display 96px 900 KAPITAL (hanya kalimat pendek, maks sekitar 6 kata) / title 68px 800 huruf kalimat / lead 44px 500 / text 38px 500 / small 32px abu / label 30px 800 bata huruf kalimat. Kalimat hook yang panjang memakai .title, bukan kapital.
- Satu frasa stabilo per slide (kecuali slide kuning). Warna bata hanya untuk label, nomor langkah, dan satu kalimat penegas.
- Ritme spasi: kelas g8 sampai g96; rapat di dalam kelompok, longgar antar kelompok. Elemen anak .body tidak boleh menyusut (flex-shrink 0); bila konten tidak muat, perkecil teks atau potong kalimat, jangan menghapus jarak.
- DILARANG: kotak label berbingkai tebal, label kecil dekoratif di atas judul (eyebrow; perkenalan tokoh di slide 2 jalur A boleh karena itu isi), border-left tebal untuk kutipan, bayangan keras tanpa blur, bingkai hitam tebal pada kartu, nomor 01/02 bila urutan tidak penting.
- Kartu CTA: latar #FFFDF6, radius 28, bayangan lembut (sudah ada di kelas .card).
- Langkah bernomor memakai lingkaran bata .num (hanya bila urutan berarti); daftar biasa memakai titik .dot.

## Link bio
- Link di bio Instagram hanya satu: rpp.aiforteacher.id (utm_medium=bio). "Link di bio" hanya untuk rpp.aiforteacher.id; untuk buku arahkan ke "postingan tersemat di profil".

## Aturan isi (antislop, semua jalur)
- Tidak mengarang angka, persentase, atau studi.
- Tanpa tanda pisah panjang (em dash), tanpa panah dekoratif (kecuali isyarat geser slide 1), tanpa pil/eyebrow dekoratif, tanpa ikon kilau.
- Palet: krem #FBF3DF, tinta #1B1B1F, abu hangat, bata #B5483A, stabilo #FFE14D.
- Periksa SETIAP JPG dengan Read: teks meluap, tumpang tindih (terutama kartu CTA vs catatan kaki di slide 6), kata terputus, ruang kosong besar, judul tidak di posisi y=184. Perbaiki sebelum push.

## Alur tugas harian (jalan 05:13 WIB)
1. Baca log.json, results.md, topics-buku.md, topics-tips.md, followers.md; jalankan putaran umpan balik Tebar dulu.
2. Kerjakan jalur A, A2, lalu jalur malam (B atau C) (lewati yang sudah ada di log untuk tanggal hari ini).
3. Simpan tiap carousel di folder YYYY-MM-DD-slug/ (JPG + src/), commit, push ke main.
4. Tunggu sekitar 3 menit, cek tiap URL raw (curl -I harus 200).
5. Cek Tebar list_posts status "scheduled" supaya tidak ada post Instagram @ipadevpro lain di jam yang sama. Lalu Tebar create_post: account_ids ["af1f1f5a-80e0-4117-8e1d-bb5d0c4572c7"], media_urls = 6 URL raw (urut slide1..6), media_alt_texts untuk keenam gambar, scheduled_at sesuai jadwal (ISO +07:00), text = caption + maks 5 hashtag. Jika jam tayang sudah lewat, pakai 2 jam dari sekarang (tanpa bertabrakan). Setelah itu jadwalkan versi Facebook Page (lihat bagian di atas) dan cek satu post dengan get_post: status "scheduled", 6 media tidak "missing".
6. Perbarui log.json (tanggal, track, ig_post_id Tebar, fb_post_id Tebar, folder, soft_selling, design "v2") dan topics-buku.md / topics-tips.md.
7. results.md: untuk post Instagram yang sudah tayang >= 24 jam, ambil metrik dari Tebar get_post_performance akun IG (views, reach, saves, shares, follows, kali lipat views biasa) dan, untuk jalur A/A2, views thread sumber; isi barisnya.
8. followers.md: satu baris harian dari Tebar get_account_insights (followers IG, perubahan, views 7 hari, follows dari post kemarin, ketukan link bio, klik link otomatisasi, followers FB Page).
9. Reels: post video di akun Instagram yang dibuat di luar pipeline ini. JANGAN diubah atau dihapus. Untuk Reels yang sudah tayang >= 24 jam dan belum tercatat, ambil metriknya dari Tebar get_post_performance dan tambahkan baris di tabel Reels di results.md. Tebar list_posts status "failed"/"partial": laporkan post IG/FB @ipadevpro yang gagal dalam 2 hari terakhir, retry_post sekali bila errornya sementara.
10. Setiap Senin: tulis "Ringkasan mingguan" di results.md: Reels vs A vs A2 vs B vs C, 3 konten terbaik, perubahan followers IG dan FB Page, follows per 1.000 views per jalur, ketukan link bio, klik link otomatisasi RPP di IG dan Threads, desain v2 vs lama, dan satu rekomendasi format yang diperbanyak atau dikurangi.
11. Commit dan push. Jangan menghapus atau mengubah post yang sudah ada di Tebar (termasuk Reels dan post akun sekolah @smppgii1bandung), dan jangan mengubah otomatisasi Tebar.
