# Playbook Threads @ipadevpro

**Ini playbook utama (sumber tunggal) sejak 27 Nov 2026**, atas permintaan Devi supaya bisa diakses di semua sesi. Lokasi: repo GitHub `ipadevpro/carousel-ipadevpro`, file `threads-playbook.md` (branch `main`). Setiap sesi/tugas membaca file ini di awal, lalu menambah entri log dan commit + push ke `main` di akhir. Playbook lama di Project (`claude/threads-ipadevpro-playbook.md`) tidak dipakai lagi.
## Aset dan penjadwalan
- Akun Tebar Threads @ipadevpro: `fec1d1ef-eb77-41b4-9b22-76782bfc615b`.
- **Sejak 24 Nov 2026 semua penjadwalan Threads lewat Tebar**, bukan Buffer (Buffer kehilangan otorisasi ke Threads). Bila Tebar menolak, laporkan; jangan kembali ke Buffer.
- **Sejak 24 Nov 2026 thread terdiri dari 11 bagian** (1 postingan utama + 10 lanjutan), batas Tebar. Sebelumnya 13 bagian.
- Tebar `create_post`: `text` = bagian 1, `threads.thread` = array 10 string (bagian 2–11, bagian 1 tidak diulang). `scheduled_at` ISO +07:00, harus di masa depan.
- Slot harian: 07.00–16.00 WIB tiap jam bulat. Hook terkuat di 12.00 dan 13.00. Slot 16.00 = guru to guru. Jam yang sudah lewat digeser ke 17.00, 18.00, dst.
- Sebelum membuat postingan, cek Tebar `list_posts` status `scheduled` (limit 50) supaya tidak dobel. Postingan affiliate Shopee (menit :30), carousel IG/FB, dan akun sekolah bukan urusan tugas ini.
- Komentar organik = replies − 10 (thread 11 bagian) atau − 12 (thread 13 bagian sebelum 24 Nov).

## Struktur thread 11 bagian
1. Hook kapital: membalik label negatif, pernyataan keras, atau "PENGUMUMAN:".
2. "Namaku: … Julukanku: Si …" lalu perannya.
3. Adegan spesifik (jam, tempat) dengan anak tanpa nama, diikuti reaksi keliru orang dewasa dengan dialog (lelah/tidak tahu, bukan jahat).
4. Sudut pandang narator.
5. Konsekuensi/eskalasi, lalu perumpamaan "Bayangkan …".
6. Titik balik oleh orang dewasa tanpa nama (tanpa cameo guru IPA).
7. "Dalam sains, ini disebut … (…)", akurat; peneliti/tahun hanya bila yakin.
8. "Wahai Guru:" tiga poin "→".
9. "Ayah, Bunda:" tiga poin "→", termasuk kapan ke profesional.
10. Penutup hangat dari narator.
11. "Fakta vs dramatisasi:" (cerita fiksi, apa yang nyata, keterbatasan bukti).

Aturan: narator = organ, zat, mikroba, area otak, atau proses tubuh ("aku"). Tidak ada murid/guru bernama, bukan pengalaman nyata Devi. Maksimal 500 karakter per bagian (cek dengan python). Tidak memberi diagnosis atau saran medis spesifik.

## Soft selling dan jembatan
- Slot 16.00: Senin, Rabu, Jumat = soft selling huruf kecil "guru to guru" dengan ajakan "komentar RPP". Hari lain = pertanyaan ke sesama guru tanpa promosi, ditutup "drop di komen ya 😊". Variasikan sudutnya.
- P.S. RPP di akhir bagian 10 pada tepat 2 thread (topik paling dekat dengan beban kerja guru).
- Jembatan IG di akhir bagian 11 pada tepat 2 thread lain (slot 12.00 dan 13.00): "Versi carousel yang bisa disimpan ada di IG @ipadevpro (Seri Jangan Dulu)."
- Otomatisasi Tebar "Threads: komentar RPP" membalas komentar berisi "RPP" dengan link preview berpelacak.
- Fakta yang boleh dipakai: Devi yang membuat alatnya, ada preview gratis, ekspor ke Word, mencakup RPP/Modul Ajar, LKPD, soal HOTS. Dilarang: klaim tak terbukti, kesaksian karangan, harga/diskon, promosi di bagian 1–9 dan 11.

## Analisis pola (diperbarui 25 Nov 2026, data 5–24 Nov)
- **Pemenang terbesar** (x usual views): tersentak saat tertidur 277x (73,7 rb), haid lebih cepat bukan ayam suntik 112x (75,3 rb), ketindihan 81x, air direbus dua kali 77x, serumen/kotoran telinga 58x (47 rb), bergelantungan tidak menambah tinggi 51x, mi instan bukan lilin 47x, nasi sisa semalam 45x, gigitan lipan 42x, remaja lapar terus 38x (26 rb), tangan panas ulek cabai 31x.
- **Tiga kelompok topik yang paling sering meledak**: (1) tidur (hypnic jerk, ketindihan, tidur mata terbuka, suara memanggil); (2) mitos makanan/dapur dengan zat "tahan panas" atau "bukan racun" (air rebus dua kali, mi instan, nasi sisa, busa rebusan ayam); (3) pubertas dan tubuh yang tumbuh (haid, tinggi badan, lapar terus, serumen, canggung growth spurt).
- **Rumus hook terbaik**: label negatif pada tubuh anak dibalik ("BUKAN ANAK YANG JOROK/RAKUS/MANJA") + larangan cara rumahan yang keliru (cotton bud, diurut, pasta gigi) + situasi malu di depan keluarga/teman.
- **Yang lemah**: guru to guru tidak pernah lebih dari 1,6x (rata-rata 0,2–0,5x); soft selling rata-rata 343 views. Topik emosi/perilaku murid tanpa unsur tubuh yang jelas (merinding Indonesia Raya, tangan basah, tertawa saat ditegur) cenderung 0,5–0,6x.
- **Tren 24 Nov**: format 11 bagian stabil di 1,0–2,1x tetapi hampir 0 komentar organik. Belum ada yang meledak; perlu dipantau apakah lebih pendek memengaruhi diskusi.
- **Tren 26 Nov (update 27 Nov)**: format 11 bagian BISA meledak: Otot Masseter/gertak gigi "bukan cacingan" 130.394 views (110x, 314 share) dalam kurang dari sehari, rekor akun. Mengonfirmasi rumus tidur + mitos "cacingan" + dialog bentakan malam hari. Benjolan leher setelah pilek 5,7x (6,7 rb). Sisanya 0,9–2,1x. Hook "BAPAK, IBU GURU:" tetap lemah (0,5–1,0x).
- **Tren 27 Nov (update 28 Nov)**: Masseter terus tumbuh ke 168 rb (221x). Hari biasa tanpa outlier naik: semua thread 1,1–3,4x, rata-rata 1.553. Hook "ANAK YANG ... BUKAN ANAK YANG JOROK. DAN ... JANGAN [cara rumahan berbahaya]" kini konsisten jadi 2 teratas harian (kutu rambut, kutil, sebelumnya ngiler, kaki bau). PENGUMUMAN tentang sensasi sesaat (brain freeze, nanas) cenderung paling bawah. Soft selling dan P.S. RPP: 0 komentar RPP baru sejak 26 Nov.
- **Tren 28 Nov (update 29 Nov)**: outlier kedua dalam 3 hari: bau mulut pagi "bukan jorok, jangan dikerik sendok" 142.944 (106,8x) dalam kurang dari sehari. Dua outlier format 11 bagian sama-sama: tidur/bangun tidur + label "jorok/cacingan" + larangan cara rumahan yang melukai + dialog keluarga. Hari biasa naik lagi (non-outlier rata-rata 2.916, semua 0,9–3,5x). Topik kulit menular (kudis, panu) di slot 12/13 paling rendah; slot jam tidak sekuat hook.
- **Tren 29 Nov (update 2 Des)**: bibir pecah "bukan panas dalam, jangan dikelupas" 33.288 (13,7x, 17 share) di slot 15.00, jauh di atas thread lain hari itu (0,4–1,9x). Menguatkan rumus label mitos ("panas dalam") + larangan cara rumahan + keluhan yang hampir semua orang alami. Slot 12/13 lagi-lagi bukan yang tertinggi (kutu air 1,9x, biang keringat 1,1x): hook lebih menentukan daripada jam. Guru to guru Minggu (ritual sebelum Senin) 834 views, tertinggi untuk slot 16.00 sejauh ini, tetap 0,3x.
- **Tren 3 Des (update 4 Des)**: hari datar tanpa outlier (thread 0,5–2,4x, rata-rata 2.199, median 1.970). Pemenang lagi-lagi label mitos "panas dalam" + larangan (gusi berdarah 5.487, 2,4x). PENGUMUMAN tentang sensasi/zat (kapsaisin 0,5x, floaters 0,7x) dan cacar air boleh mandi (0,5x) paling bawah. Empat thread dengan P.S. RPP topikal (2–3 Des) semuanya di bawah median (0,5–0,8x), tetapi thread tanpa P.S. di slot sama juga rendah, jadi belum bisa disebut P.S. menekan views. Slot 16.00 pertanyaan guru Kamis 135 views (0,1x), terendah sejauh ini.
- **Tren 4 Des (update 5 Des)**: hari datar tanpa outlier (thread 0,7–4,1x, rata-rata 2.293, median 1.943). Pemenang: hipotalamus/menendang selimut "bukan bandel" 6.732 (4,1x, 9 share) di 13.00, lagi-lagi tidur + label + larangan. Slot 16.00 berformat thread (pita suara guru) 1.531 (0,9x), 4–5 kali lipat postingan tunggal 16.00 sebelumnya; format thread mengangkat slot 16.00, tetapi tetap 0 komentar RPP.
- **Tren 5 Des (update 6 Des, data ±13–22 jam)**: dua outlier dalam satu hari. Kepala peyang bayi "bukan salah bunda, jangan bantal kacang hijau" 63.388 (34,4x, 67 komentar organik, 158 share) di 11.00 dan rewel bangun tidur siang "bukan manja, jangan dibentak" 51.258 (27,8x, 198 share) di 13.00. Menendang selimut (4 Des) naik ke 25.272 (13,7x). Tiga thread tidur/bangun tidur dalam 2 hari = 13,7x, 27,8x, 34,4x.
- **Pola mingguan (29 Nov–5 Des, 50 postingan, dikonfirmasi evaluasi 6 Des)**: kelompok tidur/bangun tidur (termasuk bayi tidur) median 13,7x (n=5) jauh di atas kulit 1,15x (n=12), mitos dapur 0,95x (n=10), gigi 0,8x (n=5), pubertas 0,6x (n=3). Hook label dibalik + larangan median 1,15x (n=30) vs PENGUMUMAN 0,8x (n=11). Slot 12.00 (1,5x) dan 15.00 (1,3x) median tertinggi, tetapi outlier muncul di 11, 13, 15: hook lebih menentukan daripada jam. Slot 16.00 berformat thread 0,7–0,8x vs postingan tunggal 0,1–0,3x.
- **Tren 6 Des (update 7 Des, data ±13–22 jam)**: dua outlier lagi, keduanya bayi + label yang membebaskan ibu dari rasa bersalah: lidah putih bayi "bukan selalu sisa susu" 32.209 (16x, 20 komentar organik, 61 share) di 08.00 dan bayi kuning "bukan karena bundanya kurang..." 18.142 (9x, 61 share) di 10.00. Bersama kepala peyang (5 Des, "bukan karena bundanya salah menidurkan", kini 74.535, 37x): **3 thread "bayi + bukan salah bunda" dalam 2 hari = 9x, 16x, 37x**. Bayi tanpa unsur menyalahkan ibu tetap biasa (Moro 1,1x, napas periodik 0,7x, kaki O 0,7x), dan thread tidur anak 6 Des justru rendah (mimpi buruk 0,6x di slot 13 jembatan IG). Jadi pemicunya bukan sekadar "tidur", melainkan rasa bersalah orang tua (terutama ibu) yang dibalik + larangan cara rumahan dari keluarga. Slot 16.00 dengan topic tag "Guru" 1.192 (0,6x), 0 komentar organik.
- **Tren 7 Des (update 8 Des, data ±13–21 jam)**: hari terbaik tanpa outlier >20x: rata-rata 7.516, median 5.377, lima thread ≥4,8x. Rumus "bayi + bukan karena bundanya..." + larangan rumahan kini terbukti di 3 hari berturut-turut (5–7 Des): peyang 47x, lidah putih 23,5x, bayi kuning 14,9x, gumoh 13,1x, tumbuh gigi 5x, napas grok-grok 4,8x, bayi kalong 2,4x (7 dari 7 thread bayi-bersalah ≥2,4x; bayi tanpa unsur menyalahkan ibu tetap ±0,7–1,6x). Label "bukan malas mandi" + larangan pemutih (akantosis) 10x. **PENGUMUMAN bisa meledak bila topiknya racun alami pada bahan pangan tradisional + cara olah turun-temurun** (rebung 10,9x); baru 1 postingan, diuji ulang 8 Des (kluwek). Slot 16.00 soft selling Senin 995 (0,7x), terendah hari itu.
- **Tren 8 Des (update 9 Des, data ±13–21 jam)**: hari terbesar sejak format 11 bagian: rata-rata 19.873, median 2.777, **tiga outlier >20x dalam sehari**: gerakan ritmis tidur balita 68.691 (37,9x, 272 share, 13.00 jembatan IG), bayi mengeden 51.905 (28,7x, 64 komentar organik, 11.00 P.S. H2), pincang setelah pilek/sinovitis 52.045 (28,7x, 140 share, 15.00); plus gigi permanen copot di sekolah 14.463 (8x, 09.00). Pola yang menyatukan keempatnya (4 postingan, 1 hari; bersama 5–7 Des): **gejala yang tampak menakutkan bagi orang tua (membentur kepala, mengeden sampai merah, tiba-tiba pincang, gigi copot) + label dibalik + larangan cara rumahan + langkah yang jelas**, tidak harus bayi atau "bukan salah bunda". Sebaliknya bayi-bersalah dengan gejala ringan/tidak menakutkan rendah: belekan 1,7x, payudara bayi 1,2x, botak belakang 1,4x. Jadi rumus "bayi + bukan salah bunda" tidak lagi 7/7 (kini 7/10 ≥2,4x); pemicu kuatnya rasa takut orang tua yang ditenangkan. PENGUMUMAN pangan tradisional (kluwek) 0,7x: rebung 10,9x belum terulang. Moluskum 0,6x (kulit tetap lemah).
- **Tren 9 Des (update 10 Des, data ±13–22 jam)**: PENGUMUMAN keselamatan rumah meledak: air raksa termometer pecah "jangan disapu/vacuum" 64.937 views (±34 kali median 7 hari, 70 komentar organik, 151 repost, 130 share) di 07.00. Bersama rebung (7 Des, 23.343), **2 dari 3 PENGUMUMAN 07.00 terakhir meledak** (kluwek 1.309 tidak): pemicunya bahaya tersembunyi di rumah/dapur yang dianggap sepele + larangan cara membersihkan/mengolah yang keliru. Sebaliknya 9 thread label dibalik + gejala menakutkan hari itu semuanya datar (920–2.374, median 1.508), jadi rumus "gejala menakutkan" 8 Des belum terulang (masih bisa tumbuh). **Catatan metrik**: sejak 9 Des angka "x usual views" Tebar mengecil karena baseline (median 10 postingan sebelumnya) ikut terdongkrak outlier (baseline ±6.300); bandingkan juga dengan median views 7 hari (±1.900).
- **Tren 10 Des (update 11 Des, data ±13–22 jam)**: outlier terbesar sejak Masseter: torsio testis "bukan selalu masuk angin, jangan dikerok/diurut" 124.955 views (43,9x, 460 share, 158 repost, 45 komentar organik) di 13.00 jembatan IG, dalam ±22 jam; rekor share akun. PENGUMUMAN baterai kancing 9.580 (07.00, 35 share): **3 dari 4 PENGUMUMAN keselamatan rumah 07.00 terakhir ≥9.500** (rebung, merkuri, baterai kancing; kluwek tidak). Leptospira (P.S. J2) 4.057. Sisanya 710–2.464 (frenulum lidah bayi 710 terendah; PENGUMUMAN spiritus 16.00 884). Pola yang menguat (torsio + pincang setelah pilek + mengeden, 3 postingan dalam 3 hari): **kegawatan yang disangka keluhan sepele ("masuk angin", "manja", "kecapekan") + larangan kerok/urut + langkah jelas ke IGD**, dengan bagian tubuh yang membuat anak malu bicara sebagai penguat. Tema musim hujan (DBD, lepto, rabies) tanpa unsur malu/sepele hanya 1,6–4 rb.
- **Tren 11 Des (update 12 Des, data ±13–22 jam)**: hari datar (rata-rata 1.922, median 1.308). Teratas justru slot 16.00: Sel Beta/diabetes tipe 1 "bukan cacingan" 5.153 (eksperimen), lalu glomerulus/pipis seperti teh setelah radang tenggorokan 4.345 (11.00); keduanya **perubahan pipis yang disangka sepele** oleh keluarga. Rumus "kegawatan disangka masuk angin/kembung + larangan urut/kerok" tidak terulang di slot jembatan IG (intususepsi 1.634, hidrokel 1.451). PENGUMUMAN keselamatan kini 3 dari 6 meledak (karbon monoksida 1.287 dan biji jarak 1.048 datar): rumus PENGUMUMAN tidak lagi bisa diandalkan tanpa unsur "cara membersihkan/mengolah yang keliru" yang sangat umum dilakukan. Thread ber-P.S. kembali terbawah (Akson 784, disleksia 904). Torsio testis (10 Des) terus tumbuh: 210.143 views (117,7x, 1.096 share, 418 repost), rekor akun.
- **Tren 12 Des (update 13 Des, data ±13–22 jam)**: kulup balita "bukan karena bundanya salah membersihkan, jangan ditarik paksa" 29.604 (14,3x, 34 komentar organik, 136 share) di 15.00, ±18 kali median hari itu (1.610). Pola bayi/balita + "bukan salah bunda" + larangan cara rumahan yang sangat umum + bagian tubuh yang membuat orang tua canggung bertanya (bersama torsio 223 rb dan mengeden 58 rb) kini 3 dari 4 postingan sejenis meledak (hidrokel 1.499 tidak). Rumus "kegawatan disangka masuk angin" di slot jembatan IG datar lagi (apendisitis 1.051); croup 4.872 dan hair tourniquet 4.989 sedang. Thread P.S. kembali terbawah (gagap 671, anemia 1.125). Torsio testis kini 223.229 views (134x, 1.197 share).
- **Pola mingguan (6–12 Des, 70 postingan, evaluasi 13 Des)**: median views per kelompok: bayi/balita 2.596 (n=22), kegawatan disangka sepele 1.894 (n=15, termasuk torsio), keselamatan rumah 1.356 (n=6, merkuri 72 rb), murid/sekolah 1.305 (n=13, terendah), guru 1.257 (n=3). Lima outlier >20x: torsio, pincang setelah pilek, gerakan ritmis tidur, merkuri, bayi mengeden; semuanya rasa takut/bersalah orang tua di rumah, tidak ada yang bertopik sekolah. Slot 11.00 (4.872) dan 13.00 (4.333) median tertinggi; slot 12.00 hanya 1.765 dan slot P.S. 09.00 1.305.
- **Slot 16.00 (3 eksperimen hook berturut-turut, 8–10 Des)**: thread guru 1.618, label dibalik anak sekolah 920–963, PENGUMUMAN keselamatan 884. Semua jenis hook di bawah median 7 hari; jam 16.00 (atau umur metrik yang paling pendek saat dinilai) tampak lemah apa pun hook-nya. Uji terakhir yang tersisa dalam aturan: topik rumah/orang tua berumus pemenang di 16.00 (11 Des).
- **Hari tanpa postingan** menurunkan views mingguan: 17, 22, 23 Nov kosong; views 7 hari turun 53% dibanding minggu sebelumnya.
- **Tren 25 Nov (hari kedua format 11 bagian)**: masih belum ada yang meledak; rentang 0,5–2,7x, rata-rata thread 1.019 views. Pemenang: hook "PENGUMUMAN:" tentang tubuh/makanan sehari-hari (hidung tersumbat bergantian 2,7x, tempe 1,7x). Hook "BAPAK, IBU GURU:" tentang emosi murid (wajah memerah) 0,6x; gigi hiu 0,5x. Komentar organik nyaris 0 (maks. 3). Dugaan: format 11 bagian atau hilangnya momentum setelah 2 hari kosong; pantau 3–5 hari lagi sebelum menyimpulkan.

## Narator/topik yang sudah dipakai (hindari mengulang)
13 Des: gas klorin (pemutih dicampur pembersih toilet/karbol, PENGUMUMAN), amonia (ruam popok/dermatitis popok iritan, bukan karena bunda jorok, jangan bedak tebal/tisu berparfum), imunoglobulin E (anafilaksis kacang di sekolah, jangan cuma minyak kayu putih di UKS), limpa (cedera stang sepeda/trauma tumpul perut, jangan diurut), selaput otak (meningitis "bukan masuk angin berat", jangan dikerok lalu ditunggu pagi), cairan empedu (muntah hijau bayi/malrotasi-volvulus, jangan dikerok/diurut), gubernakulum (testis tidak turun/kriptorkismus, jangan tunggu sunat), korteks motorik kanan (anak kidal, jangan dipukul/diikat tangan kirinya), pembuluh darah konjungtiva (perdarahan subkonjungtiva setelah batuk keras, jangan tetes ASI/air sirih), cincin umbilikus (hernia umbilikalis/pusar bodong, bukan karena gurita kurang kencang, jangan koin/diikat; slot 16.00; catatan: topik "pusar" lama 5–24 Nov berbeda).
12 Des: hidrokarbon (minyak tanah/bensin di botol air mineral, PENGUMUMAN, jangan dipancing muntah/susu), otot pilorus (stenosis pilorus, muntah menyembur bayi, bukan salah bunda menyusui, jangan ganti susu/air tajin), hemoglobin (anemia defisiensi besi, murid pucat mengantuk bukan malas, jangan dihukum lari), ion natrium (dehidrasi diare, jangan dipuasakan/teh pahit/dikerok, oralit + zinc), virus parainfluenza (croup, batuk menggonggong malam, jangan baskom air mendidih/balsem), usus buntu (apendisitis "bukan masuk angin", jangan dikerok/diurut), sehelai rambut (hair tourniquet, bayi menangis bukan kolik/ketempelan, jangan cuma minyak telon), ganglia basal (gagap perkembangan, jangan dipotong/"ulang pelan-pelan"), kulup (fimosis fisiologis/ballooning, bukan salah bunda membersihkan, jangan ditarik paksa), retina (leukokoria di foto lampu kilat, bukan sekadar efek kamera, jangan air sirih; slot 16.00).
11 Des: karbon monoksida (genset/arang/mesin mobil di ruangan tertutup, PENGUMUMAN), sinus etmoid (kelopak bengkak merah setelah pilek/selulitis periorbita-orbita, jangan daun sirih/dipencet), akson (gegar otak saat olahraga, jangan lanjut main/diurut), ester forbol (biji jarak pagar dimakan anak, PENGUMUMAN, jangan air sabun/minyak), glomerulus (pipis seperti teh + sembap setelah radang tenggorokan/GNA pascastreptokokus, jangan jamu/dipaksa minum), usus halus (intususepsi, tangis hilang-timbul, jangan diurut/dikerok), prosesus vaginalis (hidrokel/hernia inguinalis bayi "turun berok", jangan diurut/diikat), korteks temporoparietal kiri (disleksia, jangan hukuman menulis seratus kali), arteri koroner (penyakit Kawasaki, demam 5 hari, jangan cuma ganti obat panas), sel beta (diabetes tipe 1 "bukan cacingan", jangan obat cacing/kurangi minum; slot 16.00).
10 Des: ion hidroksida (baterai kancing tertelan, PENGUMUMAN), frenulum lidah (tongue-tie bayi, bukan karena ngidam, jangan digunting/digosok garam), bronkus (batuk-mengi setelah lari/bronkokonstriksi akibat olahraga), ubun-ubun besar (fontanel berdenyut, jangan parutan bawang/ditekan), otot rangka (menggigil saat demam/rigors bukan step, jangan selimut tebal/air es), plasma darah (fase kritis DBD saat demam turun, jangan langsung sekolah/jus jambu), tali sperma (torsio testis "bukan masuk angin", jangan dikerok), Leptospira (demam + nyeri betis setelah banjir/leptospirosis, jangan cuma diurut), virus rabies (gigitan anjing/kucing, jangan kopi/minyak tanah), uap metanol (spiritus dituang ke pembakar menyala/flashback, PENGUMUMAN; slot 16.00).
5–24 Nov: pilek/antibiotik, gigi berlubang, haid keramas, ciki ngebul, radang tenggorokan, ketindihan, cacingan, tomcat, jengkolan, kesurupan massal, getah mangga, kedutan mata (2x), telinga berdenging (2x), mata juling, pandangan gelap, merinding, permen karet, lipan, hypnic jerk, kalajengking, mengigau, gundul, bintik putih kuku (2x), bunyi jari, mimpi gigi copot, night terror, patil lele, mandi malam, tidur mata terbuka, nyamuk, growing pains, kail pancing, mata minus/wortel, biji jambu, linglung magrib, sunburn, gula hiperaktif, suara memanggil, mandi setelah olahraga, murid menguap (2x), jerawat (2x), kehujanan, jamur liar, ulek cabai, berenang setelah makan, bangun jam tiga, memar, air dingin setelah lari, kaporit, bergelantungan, getah talas, seblak, sosok gelap, mi instan, keramik ambeien, déjà vu, bayam, ponsel dekat bantal, kopi, angkat beban, micin, haid dini, semangka, jarum pentul, air rebus dua kali, nasi sisa (2x), ayam dicuci, udang + vitamin C, gorengan + air dingin, beras plastik, ginekomastia, botol di mobil, keputihan, aturan lima detik, jelantah, telur cokelat, panci aluminium, telur + madu, ikan cacingan, haid es, microwave, jari keriput, air semalam, es batu, pusar, madu kristal, ceker, bawang merah demam, haid tak teratur, tidur setelah makan, kangkung, pingsan upacara, bau ketiak, susu UHT, suara pecah, kerokan, kresek hitam, mimisan, cegukan, kesemutan, solanin kentang, cincin hijau telur, bersin cahaya, canggung growth spurt, melatonin, keseleo, blank saat dipanggil, begadang, telur mengapung, tertawa ditegur, apel cokelat, Osgood-Schlatter, roti berjamur, payudara tumbuh, menatap ke atas, iris bawang, kulit susu, kerupuk melempem, merinding lagu, lapar remaja, tumit Sever, stretch mark, perut Senin, pisang bintik, busa rebusan, serumen, pare pahit, remaja nekat, telapak basah, mood remaja, anak laki-laki menangis, izin toilet, tas berat, kacamata minus, gigi kuning, luka bubuk kopi, sariawan, ketombe, kaki bau.
25 Nov: konka (siklus nasal), Rhizopus (tempe), gigi seri dewasa (gigi hiu), korteks prefrontal (sleepwalking), pembuluh darah pipi (blushing), neutrofil (bisul/telur), histamin (tongkol/skombroid), vasopresin (ngompol), adenoid (mendengkur).
26 Nov: bromelain (lidah perih nanas), kelenjar ludah (ngiler), kompleks motorik migrasi (perut bunyi di kelas), melanosit (uban remaja), tuba Eustachius (telinga budeg karyawisata), lempeng pertumbuhan kaki (sepatu cepat sempit), bakteri usus besar (kentut di kelas), otot masseter (gertak gigi/bruksisme), kelenjar getah bening (benjolan leher setelah pilek).
27 Nov: kasein (susu + jeruk), HPV kulit (kutil/kodok), Streptococcus mutans (ulat gigi; catatan: topik gigi berlubang sudah pernah dipakai sebelum 25 Nov, narator berbeda), memori kerja (doorway effect), saraf trigeminal (brain freeze), kutu rambut (pedikulosis), kelenjar kelopak mata (bintitan/hordeolum), sistem vestibular (mabuk perjalanan), otot siliaris (mata pegal layar).
28 Nov: folikel rambut (rontok/telogen), beta-karoten (karotenemia/telapak kuning), bakteri anaerob lidah (bau mulut pagi), serat otot (DOMS/pegal class meeting), otot betis (kram malam), tungau Sarcoptes (skabies/kudis santri), Malassezia (panu), adenovirus (konjungtivitis/belekan), kuku jempol kaki (cantengan/kuku tumbuh ke dalam).
9 Des: merkuri (termometer raksa pecah jangan disapu/vacuum, PENGUMUMAN), kapiler ujung jari (akrosianosis bayi, jangan balsem), dasar kuku (jari terjepit pintu kelas/hematoma subungual, jangan jarum panas), eosinofil (eritema toksikum bayi baru lahir, bukan karena bunda makan udang), karbon dioksida (balita menahan napas sampai biru/breath-holding spell, jangan disembur), sistem saraf bayi (kolik sore, bukan ASI encer, jangan air tajin/diguncang), ligamen anular (pulled elbow/nursemaid's elbow, jangan tukang urut), racun bulu ulat (dermatitis ulat saat kerja bakti, jangan gosok rambut/minyak tanah), HHV-6 (roseola, ruam setelah demam turun, jangan kompres alkohol), talamus (murid menatap kosong/kejang absans, bukan selalu melamun; slot 16.00).
8 Des: ginokardin (kluwek/picung segar belum diolah, PENGUMUMAN), saluran air mata (bayi belekan/sumbatan duktus nasolakrimalis, jangan air sirih), ligamen periodontal (gigi permanen copot/avulsi di sekolah, simpan di susu), estrogen dari ibu (payudara bayi bengkak/witch's milk, jangan dipencet), otot dasar panggul (bayi mengeden/diskezia, jangan colok batang sabun), rambut bayi (botak kepala belakang/alopesia oksipital, jangan kemiri bakar/tengkurap), gerakan ritmis tidur (balita mengayun/membentur kepala sebelum tidur), virus moluskum (moluskum kontagiosum, jangan dipencet), selaput sendi pinggul (pincang setelah pilek/sinovitis transien, jangan tukang urut), asam lambung (guru perih jam satu siang/dispepsia; slot 16.00).
7 Des: taksifilin (rebung segar direbus panci terbuka), sfingter esofagus bawah (bayi gumoh/refluks fisiologis, jangan tengkurap/air putih), adrenalin (tangan gemetar saat presentasi), sawar kulit (dermatitis atopik/gatal malam, jangan air panas/balsem), gigi seri susu (rewel tumbuh gigi, jangan kalung tumbuh gigi), saluran hidung bayi (napas "grok-grok"/kongesti neonatal, jangan balsem), nukleus suprakiasmatik (bayi "kalong"/ritme sirkadian, jangan obat tidur), insulin (akantosis nigrikans "bukan daki", jangan batu apung), melitin (sengatan lebah saat Pramuka, jangan odol), otot penegak tulang belakang (punggung guru setelah koreksi, jangan diinjak; slot 16.00).
6 Des: fitohemaglutinin (kacang merah setengah matang), Candida albicans (lidah putih bayi/oral thrush), pembuluh darah kulit kepala (benjol/hematoma kulit kepala), bilirubin (bayi kuning/ikterus neonatorum), rektum (menahan BAB di sekolah/sembelit fungsional), neuron (kejang demam), tidur REM (mimpi buruk), refleks Moro (bayi "kagetan"), pusat napas batang otak (napas periodik bayi), katup vena (kaki guru bengkak/varises, slot 16.00).
5 Des: kukurbitasin (mentimun pahit, ujung digosok), tulang kering (kaki O bayi/genu varum, jangan dibedong kencang), betasianin (pipis merah setelah buah naga/pseudohematuria), prostaglandin (nyeri haid/dismenore primer), tulang tengkorak bayi (kepala peyang/plagiosefali, jangan bantal kacang hijau), kulit pipi (pitiriasis alba "bukan cacingan"), tidur gelombang lambat (rewel bangun tidur siang/inersia tidur), tulang belakang (skoliosis remaja, jangan tukang urut), Clostridium tetani (tertusuk paku, jangan minyak tanah), kandung kemih (guru menahan pipis, slot 16.00).
4 Des: batang rambut (bulu dicukur tidak tambah lebat), kelenjar minyak kulit kepala bayi (kerak susu/cradle cap, ubun-ubun boleh dikeramas), epiglotis (tersedak masih batuk, jangan colok jari/nasi), kornea (kelilipan, jangan kucek/jilat), tetrodotoksin (ikan buntal tahan panas), lendir hidung (mengupil, jangan cotton bud), hipotalamus (menendang selimut/termoregulasi tidur), molar pertama permanen (geraham 6 tahun bukan gigi susu), kutikula (menggigit kuku saat ulangan, jangan cabai), pita suara (suara guru habis/nodul, slot 16.00).
3 Des: badan vitreus (floaters/"cacing mata", air sirih), laktase (intoleransi laktosa/mulas setelah susu), alveolus (tidur depan kipas/"paru-paru basah"), gingiva (gusi berdarah/"panas dalam"), virus varisela-zoster (cacar air boleh mandi), dermis (luka bakar knalpot/odol), keratin (keratosis pilaris/"kulit ayam"), kapsaisin (pedas tidak padam dengan air es), virus gondongan (blau, tetap masuk sekolah).
2 Des: spora Clostridium botulinum (madu untuk bayi), refleks muntah (mual saat sikat gigi), aflatoksin (kacang berjamur digoreng), dentin (gigi ngilu minum es), vena bawah mata (lingkar hitam), sudut bibir (keilitis angularis), kulit tumit (tumit pecah), linamarin (singkong pahit), Staphylococcus aureus (impetigo/koreng "darah kotor").
29 Nov: isoaliin (bawang putih hijau di acar), papila filiformis (lidah geografis), tungau debu rumah (rinitis alergi/bersin pagi), sel mast (biduran/urtikaria), otot sternokleidomastoideus (salah bantal/tortikolis), Trichophyton (kutu air/tinea pedis), kelenjar keringat ekrin (biang keringat/miliaria), kulit liang telinga (otitis eksterna setelah renang), kulit bibir (bibir pecah karena dijilat).

## Eksperimen
Aturan (sejak 29 Nov 2026, permintaan Devi): satu variabel per hari, sisanya pembanding; run besok mengisi hasil (menang/kalah/belum jelas). Masalah prioritas: komentar RPP mandek di 7 sejak 26 Nov (0 klik), slot 16.00 rata-rata 270–390 views.

### 13 Des 2026: replikasi ketiga topik rumah/orang tua di slot 16.00, kini dengan rumus terkuat minggu ini (bayi + "bukan salah bunda" + larangan cara rumahan yang sangat umum)
- Hipotesis: Retina (12 Des) belum jelas karena topiknya jarang dialami, bukan karena jamnya. Thread 16.00 dengan rumus yang baru saja meledak di 15.00 (kulup 29.604: bayi/balita + bukan salah bunda + larangan kebiasaan rumahan yang hampir semua keluarga kenal) akan mencapai ≥3.800 views (±2 kali median 7 hari) dan di atas median thread hari ini.
- Variabel: sama dengan 11–12 Des (topik/audiens slot 16.00 = rumah/orang tua), dengan topik yang dipilih dari rumus terkuat. Format tetap thread 11 bagian, hook label dibalik; aturan Minggu (tanpa promosi) dengan pertanyaan guru huruf kecil di akhir bagian 10 ("guru to guru: minggu sore begini, pernah ada orang tua murid curhat soal kesehatan anaknya ke Bapak/Ibu, bukan ke dokter? ... drop di komen ya 😊"). Diuji: 16.00 Cincin Umbilikus (pusar bodong/hernia umbilikalis, bukan karena gurita kurang kencang, jangan ditempel koin/diikat). Pembanding: Sel Beta 6.316, Retina 1.894, thread 16.00 bertopik guru/sekolah 4–10 Des (926–1.670), median 9 thread lain hari ini.
- P.S. RPP tetap di 2 thread (bukan variabel): M1 09.00 Imunoglobulin E/anafilaksis ("materi sistem imun atau P3K: mau contoh soal HOTS 'apa yang kamu lakukan bila temanmu sesak setelah jajan'? Komentar RPP"), M2 14.00 Korteks Motorik Kanan/kidal ("mau bikin LKPD menulis yang ramah murid kidal atau pembelajaran berdiferensiasi, komentar RPP").
- Metrik (24–48 jam): views 16.00 vs median 7 hari dan median hari ini, komentar organik (replies − 10, termasuk jawaban guru), share.
- Keputusan yang disiapkan: bila ≥3.800 → menang 2 dari 3; usulkan ke Devi agar slot 16.00 resmi berisi thread rumah/orang tua berumus pemenang dengan soft selling/pertanyaan guru di bagian 10. Bila 1.500–3.800 → slot 16.00 bertopik rumah/orang tua stabil ±1–1,5x median (lebih baik daripada topik guru), tetapi tidak istimewa; hentikan eksperimen slot 16.00 dan pakai format ini sebagai bawaan. Bila <1.500 → Sel Beta kebetulan; kembali ke kesimpulan 10 Des (jam 16.00 lemah).
- Hasil: (diisi run 14 Des)

### 12 Des 2026: replikasi topik rumah/orang tua berumus pemenang di slot 16.00 (konfirmasi 11 Des)
- Hipotesis: kemenangan Sel Beta (5.153, teratas 11 Des) berasal dari topik/audiens (orang tua di rumah + gejala yang disangka sepele + label mitos + larangan cara rumahan), bukan kebetulan topik diabetes. Thread 16.00 lain dengan rumus yang sama akan kembali ≥2x median 7 hari (≥3.800 views) dan di atas median thread hari ini.
- Variabel: sama dengan 11 Des (topik/audiens slot 16.00 = rumah/orang tua). Format tetap thread 11 bagian, hook label dibalik; aturan Sabtu (tanpa promosi) dengan pertanyaan guru huruf kecil di akhir bagian 10 ("guru to guru: pernah menemukan hal kecil di sekolah yang ternyata penting untuk kesehatan murid? ... drop di komen ya 😊"). Diuji: 16.00 Retina (pupil putih di foto lampu kilat/leukokoria "bukan sekadar efek kamera", jangan air sirih). Pembanding: Sel Beta 16.00 (5.153), thread 16.00 4–10 Des (884–1.618), median 9 thread lain hari ini.
- P.S. RPP tetap di 2 thread (bukan variabel): L1 09.00 Hemoglobin/anemia ("mengajar sistem peredaran darah: LKPD 'cek label zat besi di bungkus makanan' plus soal HOTS, siap ekspor Word? Komentar RPP"), L2 14.00 Ganglia Basal/gagap ("menyiapkan presentasi atau diskusi kelompok: LKPD dengan beberapa pilihan cara menyampaikan hasil kerja? Komentar RPP").
- Metrik (24–48 jam): views 16.00 vs median 7 hari dan vs median hari ini, komentar organik (replies − 10, apakah ada jawaban guru atas pertanyaan), share.
- Keputusan yang disiapkan: bila ≥3.800 → menang terkonfirmasi (2 dari 2); slot 16.00 tetap memakai topik rumah/orang tua berumus pemenang, soft selling/pertanyaan guru di bagian 10 (usulan ke Devi untuk dijadikan aturan). Bila 1.500–3.800 → belum jelas, nilai bersama data 48 jam. Bila <1.500 → Sel Beta kebetulan; kembali ke kesimpulan 10 Des (jam 16.00 lemah).
- Hasil (dinilai 13 Des 05.10 WIB, ±13 jam): **belum jelas**. Thread 16.00 Retina (leukokoria) 1.894 views (Tebar 0,9x; ±1,0 kali median 7 hari 1.894), 0 komentar organik (10 balasan = bagian thread; pertanyaan guru tidak dijawab), 0 repost, 0 share. Di antara ambang 1.500–3.800; peringkat 4 dari 10 dan di atas median hari itu (1.610), tetapi jauh di bawah Sel Beta (kini 6.316 pada ±37 jam). Topik retina/kanker mata lebih jarang dialami pembaca daripada pipis/cacingan. Tetap di atas semua thread 16.00 bertopik guru/sekolah (926–1.670). Sesuai aturan "belum jelas", diulang sekali lagi dengan rumus terkuat minggu ini (13 Des).

### 11 Des 2026: topik thread slot 16.00 (anak di rumah, kegawatan berlabel "cacingan" untuk orang tua) vs topik guru/sekolah
- Hipotesis: tiga jenis hook di 16.00 (8–10 Des) semuanya lemah, tetapi ketiganya bertopik guru/sekolah/lab yang pembacanya sempit. Thread 16.00 dengan rumus pemenang untuk orang tua (gejala yang disangka sepele di rumah + label mitos "cacingan" + larangan cara rumahan + langkah jelas) akan mencapai ≥2x median 7 hari (≥4.000 views). Bila tetap <1.500, jam 16.00 sendiri yang lemah (konfirmasi keempat) dan aturan slot perlu diubah oleh Devi.
- Variabel: topik/audiens thread slot 16.00 saja (rumah/orang tua vs guru/sekolah). Format tetap thread 11 bagian, hook label dibalik; soft selling Jumat tetap di akhir bagian 10 ("p.s. guru to guru: jumat sore begini, akhir pekan sering kepotong RPP minggu depan ya ... komentar RPP 😊"). Diuji: 16.00 Sel Beta (diabetes tipe 1 "bukan tanda cacingan", jangan cuma obat cacing/kurangi minum). Pembanding: thread 16.00 4–10 Des (884–1.618, median 1.250) dan median 9 thread lain hari ini.
- P.S. RPP tetap di 2 thread (bukan variabel): K1 09.00 Akson/gegar otak ("Bapak/Ibu guru PJOK atau wali kelas yang sedang menyiapkan materi keselamatan saat berolahraga: komentar RPP..."), K2 14.00 disleksia ("pembelajaran berdiferensiasi: mau contoh LKPD dengan instruksi pendek dan bertahap...? Komentar RPP").
- Metrik (24–48 jam): views 16.00 vs median 7 hari dan pembanding 16.00, komentar organik, share, komentar RPP/klik otomatisasi.
- Keputusan yang disiapkan: bila 16.00 ≥4.000 → topik/audiens yang menentukan; slot 16.00 memakai topik rumah/orang tua berumus pemenang (soft selling/pertanyaan guru tetap di bagian 10), diulang sekali untuk konfirmasi. Bila 1.500–4.000 → belum jelas, ulangi sekali. Bila <1.500 → jam 16.00 lemah apa pun isinya; berhenti menguji isi slot 16.00 dan tunggu keputusan Devi soal aturan slot.
- Hasil (dinilai 12 Des 05.10 WIB, ±13 jam): **menang (perlu konfirmasi)**. Thread 16.00 Sel Beta 5.153 views (Tebar 2,9x; ±2,7 kali median 7 hari 1.904), 1 komentar organik, 2 repost, 2 share; **tertinggi hari itu** (9 thread lain 784–4.345, median 1.308) dan ±4 kali median thread 16.00 sebelumnya (884–1.618). Pertama kalinya slot 16.00 menjadi teratas harian, jadi jam 16.00 bukan penghambat utama; topik/audiens (rumah/orang tua + rumus pemenang) yang menentukan. Soft selling Jumat di bagian 10: 0 komentar RPP (otomatisasi tetap 7 terpicu, 0 klik). Sesuai keputusan yang disiapkan, diulang sekali untuk konfirmasi (12 Des).

### 10 Des 2026: hook PENGUMUMAN keselamatan (bahaya tersembunyi + larangan cara keliru) di slot 16.00
- Hipotesis: slot 16.00 tetap lemah dengan hook label dibalik, baik topik tubuh guru (median 1.486) maupun anak di sekolah (Talamus 920). Hook yang paling kuat minggu ini adalah PENGUMUMAN tentang bahaya tersembunyi di rumah/dapur + larangan cara keliru (rebung 23.343, merkuri 64.937, keduanya 07.00). Bila jenis hook yang menentukan (bukan jam), PENGUMUMAN keselamatan yang relevan untuk guru dan orang tua di slot 16.00 akan mencapai ≥2x median 7 hari (≥3.800 views) dan memancing ≥3 komentar organik pada pertanyaan guru di bagian 10.
- Variabel: jenis hook thread slot 16.00 saja (PENGUMUMAN keselamatan vs label dibalik). Format tetap thread 11 bagian; isi sesuai aturan Kamis (pertanyaan ke sesama guru tanpa promosi, "drop di komen ya 😊" di akhir bagian 10). Diuji: 16.00 Uap Metanol (spiritus dituang ke pembakar yang masih menyala, PENGUMUMAN). Pembanding: thread 16.00 sebelumnya 4–9 Des (920–1.618, median 1.486) dan PENGUMUMAN 07.00 hari ini (baterai kancing) sebagai pembanding jam untuk jenis hook yang sama.
- P.S. RPP tetap di 2 thread (bukan variabel): J1 09.00 Bronkus ("guru PJOK atau IPA yang sedang mengajar sistem pernapasan: mau LKPD 'napas sebelum dan sesudah lari' plus soal HOTS-nya, siap ekspor Word? Komentar RPP"), J2 14.00 Leptospira ("musim hujan, sekolah biasanya kerja bakti ... pelajaran tentang penularan penyakit dari hewan, komentar RPP").
- Metrik (24–48 jam): views 16.00 dibanding median 7 hari dan pembanding 16.00, komentar organik (replies − 10), share; views 07.00 (baterai kancing) untuk melihat apakah PENGUMUMAN keselamatan konsisten.
- Keputusan yang disiapkan: bila 16.00 ≥3.800 → slot 16.00 memakai PENGUMUMAN keselamatan sekolah/rumah (diulang sekali untuk konfirmasi), dan PENGUMUMAN boleh 2 per hari. Bila 1.500–3.800 → belum jelas, ulangi sekali. Bila <1.500 → slot jam 16.00 sendiri lemah; usulkan ke Devi agar aturan prompt mengizinkan menukar slot guru ke jam lain (mis. 12.00) untuk satu hari uji.
- Hasil (dinilai 11 Des 05.20 WIB, ±13 jam): **kalah**. Thread 16.00 Uap Metanol (spiritus) 884 views (Tebar 0,3x; ±0,45 kali median 7 hari 1.991), 2 komentar organik, 0 repost, 0 share; di bawah ambang 1.500 dan di bawah semua pembanding 16.00 (920–1.618). Pembanding jenis hook yang sama di 07.00 (baterai kancing) 9.580 (35 share): hook PENGUMUMAN keselamatan kuat di pagi hari, tetapi tidak di 16.00. Tiga jenis hook berbeda di 16.00 (thread guru, label dibalik anak sekolah, PENGUMUMAN) semuanya <1.700 → sesuai keputusan yang disiapkan, slot jam 16.00 sendiri tampak lemah (catatan: thread 16.00 juga selalu dinilai pada umur metrik paling pendek, ±13 jam). Usulan ke Devi: izinkan satu hari uji menukar postingan guru ke jam lain (mis. 12.00) dan menaruh thread berumus pemenang di 16.00, atau menghapus kewajiban slot 16.00.

### 9 Des 2026: rumus hook pemenang di slot 16.00 (thread guru bertubuh-guru → thread anak di sekolah berlabel dibalik)
- Hipotesis: slot 16.00 berformat thread selalu 0,6–0,9x (1.069–1.618 views, 0–1 komentar organik) karena topiknya tubuh guru (pita suara, kandung kemih, katup vena, punggung, lambung), bukan karena jamnya. Thread 16.00 bertopik anak dengan rumus pemenang (label dibalik pada anak + larangan reaksi keliru + gejala yang tampak mengkhawatirkan) yang tetap relevan untuk guru akan mencapai ≥2x (≥3.500 views). Bila tercapai, slot 16.00 bisa memakai topik anak/sekolah, dan soft selling ikut terbaca lebih banyak orang.
- Variabel: rumus/topik hook thread slot 16.00 saja. Format tetap thread 11 bagian, soft selling Rabu tetap di akhir bagian 10 (huruf kecil "p.s. guru to guru ... komentar RPP 😊"). Diuji: 16.00 Talamus (murid menatap kosong beberapa detik "bukan selalu melamun", jangan langsung dibentak; kejang absans). Pembanding: thread 16.00 sebelumnya 4–8 Des (pita suara 1.571, kandung kemih 1.486, katup vena 1.250, punggung guru 1.069, asam lambung 1.618; median 1.486, 0,6–1,0x) dan median 9 thread lain hari ini.
- P.S. RPP tetap di 2 thread (bukan variabel): I1 09.00 dasar kuku ("RPP atau LKPD keselamatan di kelas, P3K jari terjepit"), I2 14.00 racun bulu ulat ("bahan IPA cara hewan mempertahankan diri ... RPP, LKPD, soal HOTS").
- Metrik (24–48 jam): views dan x usual 16.00, komentar organik (replies − 10), komentar RPP/klik otomatisasi.
- Keputusan yang disiapkan: bila 16.00 ≥2x (≥3.500) → slot 16.00 memakai topik anak/sekolah berumus pemenang (soft selling/pertanyaan guru tetap di bagian 10), diulang sekali untuk konfirmasi. Bila 1–2x → belum jelas, ulangi sekali. Bila <1x → jam 16.00 memang lemah; eksperimen berikutnya memindahkan thread guru ke jam lain atau menguji slot.
- Hasil (dinilai 10 Des 05.15 WIB, ±13 jam): **kalah**. Thread 16.00 Talamus 920 views (Tebar 0,1x; ±0,5 kali median 7 hari), 1 komentar organik, 1 repost, 0 komentar RPP; di bawah semua pembanding thread guru 16.00 (1.069–1.618, median 1.486) dan median 9 thread lain hari itu (1.508). Rumus label dibalik pada anak tidak mengangkat slot 16.00. Catatan: hari itu 9 thread label dibalik lain juga datar, hanya PENGUMUMAN 07.00 (merkuri, 64.937) yang meledak. Sesuai keputusan yang disiapkan (<1x), variabel berikutnya bukan topik anak vs guru; karena aturan prompt mengunci postingan slot 16.00 di jam 16.00, eksperimen 10 Des menguji jenis hook pemenang baru (PENGUMUMAN keselamatan) di slot itu.

### 8 Des 2026: replikasi, kedua P.S. RPP di thread berumus kuat (bayi + "bukan karena bundanya..."), slot outlier 08.00 dan 11.00
- Hipotesis: lanjutan 7 Des (belum jelas). Bila P.S. ditaruh di dua thread berumus pemenang sekaligus, peluang salah satunya meledak (≥10.000 views) naik, sehingga P.S. dibaca 10.000–30.000 orang. Bila tetap 0 komentar RPP pada jangkauan sebesar itu, masalahnya audiens/ajakan, bukan jangkauan.
- Variabel: jenis thread pembawa P.S. (keduanya berumus kuat; 7 Des hanya satu). Bunyi menyapa orang tua yang juga guru, karena pembaca thread bayi adalah orang tua. Diuji: 08.00 Saluran Air Mata (bayi belekan, jangan air sirih), P.S. H1 "Untuk Ayah/Bunda yang juga guru dan besok tetap mengajar setelah semalaman begadang: saya membuat generator RPP, LKPD, dan soal HOTS, ada preview gratisnya. Komentar RPP..."; 11.00 Otot Dasar Panggul (bayi mengeden/diskezia, jangan colok batang sabun), P.S. H2 "Bunda yang sedang cuti melahirkan tapi sudah memikirkan modul ajar semester depan: komentar RPP, saya balas link preview gratis...". Pembanding: G1/G2 7 Des (7.433 dan 2.272, 0 RPP), 14 thread ber-P.S. sebelumnya (0 RPP), dan 7 thread lain hari ini tanpa P.S.
- Metrik (24–48 jam): views dan x usual 08.00 dan 11.00, komentar RPP/klik otomatisasi (sebelum: 7 terpicu, 7 terkirim, 0 klik), komentar organik.
- Keputusan yang disiapkan: bila total views 08.00 + 11.00 ≥15.000 (atau salah satunya ≥10.000) dan tetap 0 komentar RPP → **hentikan eksperimen P.S. di Threads** (P.S. tetap dipasang sesuai aturan prompt, tetapi bukan lagi variabel), dan eksperimen pindah ke variabel lain (mis. PENGUMUMAN racun pangan tradisional, slot jam). Rekomendasi final ke Devi: pindahkan ajakan utama ke IG @ipadevpro/komunitas guru atau ganti kata kunci jadi tawaran bahan gratis ("LKPD"). Bila ada ≥1 komentar RPP → P.S. selalu di thread bayi berumus kuat. Bila keduanya <5.000 → belum jelas lagi; nilai ulang 9 Des.
- Hasil (dinilai 9 Des 05.10 WIB, ±13–21 jam): **kalah (ambang keputusan tercapai)**. 11.00 Otot Dasar Panggul (P.S. H2) meledak: 51.905 views (28,7x, 64 komentar organik, 148 share); 08.00 Saluran Air Mata (P.S. H1) 3.000 (1,7x). Gabungan 54.905, jauh di atas ambang 15.000, tetapi **0 komentar RPP** (otomatisasi tetap 7 terpicu, 7 terkirim, 0 klik; terakhir 26 Nov). Sesuai keputusan yang disiapkan: eksperimen P.S. di Threads dihentikan (P.S. tetap dipasang di 2 thread sesuai aturan prompt, tetapi bukan lagi variabel). Kesimpulan: jangkauan bukan masalahnya; P.S. sudah dibaca ±52 rb orang tanpa satu pun komentar RPP. Rekomendasi final ke Devi: pindahkan ajakan utama ke IG @ipadevpro/komunitas guru, atau ganti tawaran menjadi bahan gratis dengan kata kunci baru (mis. "LKPD") lewat otomatisasi baru (butuh keputusan Devi).

### 7 Des 2026: P.S. RPP ditaruh di thread berumus kuat (bayi + label dibalik, slot 11.00) vs thread sekolah biasa (09.00)
- Hipotesis: 14 thread ber-P.S. sejauh ini semuanya thread biasa (±900–2.000 views); belum pernah ada P.S. di thread yang meledak (outlier 18–75 rb views). Bila 0 komentar RPP disebabkan jangkauan, P.S. di thread berumus pemenang (bayi + "bukan manja" + larangan rumahan + malam hari) akan dibaca 10–50 kali lebih banyak orang dan memancing ≥1 komentar RPP. Bila thread itu meledak dan tetap 0, audiens Threads memang bukan pembeli (konfirmasi untuk pindah kanal).
- Variabel: jenis thread pembawa P.S. (bunyi P.S. menyesuaikan pembacanya). Diuji: 11.00 Gigi Seri Susu (rewel tumbuh gigi, jangan kalung), P.S. G1 "Untuk Bapak/Ibu guru yang malamnya ikut begadang menemani si kecil tumbuh gigi: supaya waktu menyiapkan kelas tidak ikut tersita, saya membuat generator RPP, LKPD, dan soal HOTS. Komentar RPP...". Pembanding: 09.00 Adrenalin (presentasi di kelas), P.S. G2 gaya topikal lama "mau LKPD 'ukur denyut nadi sebelum dan sesudah presentasi' plus soal HOTS-nya, siap ekspor Word? Komentar RPP..."; plus soft selling 16.00 (thread punggung guru, tanpa topic tag).
- Metrik (24–48 jam): views dan x usual 11.00 vs 09.00, komentar RPP/klik otomatisasi (sebelum: 7 terpicu, 7 terkirim, 0 klik; terakhir 26 Nov), komentar organik.
- Keputusan yang disiapkan: bila 11.00 ≥10.000 views dan ada komentar RPP → taruh P.S. di thread berumus kuat (bukan di thread sekolah). Bila 11.00 ≥10.000 views dan tetap 0 → hentikan eksperimen P.S. di Threads dan tunggu keputusan Devi soal kanal lain. Bila 11.00 tidak meledak → belum jelas, ulangi sekali di slot yang menjadi outlier berikutnya.
- Hasil (dinilai 8 Des 05.15 WIB, ±18 jam): **belum jelas, cenderung kalah**. Thread P.S. G1 (11.00 gigi seri susu) 7.433 views (5,0x, 7 komentar organik, 20 share), 3,3 kali pembanding G2 (09.00 adrenalin, 2.272, 1,5x). Jangkauan P.S. naik, tetapi keduanya 0 komentar RPP; otomatisasi tetap 7 terpicu, 7 terkirim, 0 klik (terakhir 26 Nov). Belum mencapai ambang 10.000, jadi sesuai rencana diulang sekali (8 Des). Thread 16.00 soft selling (punggung guru) 995 views, 0 komentar RPP. Total kini 16 thread ber-P.S. + 2 thread soft selling 16.00 tanpa satu komentar RPP.

### 6 Des 2026: topic tag Threads "Guru" pada thread slot 16.00
- Hipotesis: thread 16.00 sudah dibaca ±1.400 orang, tetapi 0 komentar organik dari guru (4 dan 5 Des), karena distribusi Threads mengikuti audiens orang tua yang membaca thread edukasi. Menambah topic tag "Guru" (fitur Threads lewat Tebar `threads.topic_tag`) akan menyodorkan thread ke pembaca yang mengikuti topik guru, sehingga komentar organik guru ≥3 dan views tidak turun (≥1.000).
- Variabel: topic tag "Guru" pada slot 16.00 saja. Format tetap sama dengan 4–5 Des (thread 11 bagian bertema guru, narator tubuh, Minggu tanpa promosi, pertanyaan "drop di komen ya 😊" di akhir bagian 10). Diuji: 16.00 Katup Vena (kaki guru bengkak setelah berdiri). Pembanding: 16.00 pita suara 4 Des (1.563, 0 komentar organik) dan kandung kemih 5 Des (1.366, 0 komentar organik); 9 thread lain hari ini tanpa topic tag.
- P.S. RPP tetap di 2 thread (bukan variabel): F1 di 09.00 benjol kepala "mau contoh LKPD 'P3K sederhana saat teman terbentur' yang tinggal dicetak? Komentar RPP"; F2 di 11.00 menahan BAB di sekolah "mengajar sistem pencernaan: mau soal HOTS dari kasus ini? Komentar RPP".
- Metrik (24–48 jam): views dan x usual 16.00, komentar organik (replies − 10) dan isinya (dari guru atau bukan), komentar RPP/klik otomatisasi.
- Keputusan yang disiapkan: bila komentar organik ≥3 tanpa penurunan views, pakai topic tag "Guru" di setiap slot 16.00 dan uji di thread P.S. RPP. Bila tetap 0, ajakan RPP di Threads tidak punya audiens guru; usulkan ke Devi memindahkan ajakan ke IG/komunitas guru (lihat Evaluasi mingguan 6 Des).
- Hasil (dinilai 7 Des 05.20 WIB, ±20 jam): **kalah**. Topic tag "Guru" terpasang (dicek lewat get_post), tetapi thread katup vena 16.00 hanya 1.192 views (0,6x), 10 balasan = 0 komentar organik, 0 repost/share; lebih rendah dari pembanding pada umur serupa (kandung kemih 1.366, pita suara 1.531). Komentar RPP: 0 baru (tetap 7 terpicu, 0 klik). P.S. F1 benjol kepala 904 (0,4x, terendah hari itu), F2 menahan BAB 1.804 (0,9x): 0 komentar RPP. Kesimpulan: topic tag tidak membawa audiens guru; tag tidak dipakai lagi. Sesuai keputusan yang disiapkan, usulan memindahkan ajakan RPP ke IG/komunitas guru disampaikan ke Devi (lihat ringkasan 7 Des).

### 5 Des 2026: replikasi format thread slot 16.00 di hari non-promosi (Sabtu)
- Hipotesis: kenaikan views slot 16.00 pada 4 Des (1.531 vs ±346) berasal dari format thread, bukan kebetulan topik. Thread 11 bagian bertema guru tanpa promosi (kandung kemih: guru menahan pipis) akan kembali ≥1.000 views (≥0,5x), dan karena pertanyaan "drop di komen" ditujukan ke guru di akhir bagian 10, memancing ≥3 komentar organik (pertanyaan guru tunggal sebelumnya: 0–4 balasan, 135–843 views). Komentar organik dari guru adalah sinyal apakah pembaca thread memang ada guru.
- Variabel: format slot 16.00 (thread vs postingan tunggal) pada hari tanpa promosi; isi tetap aturan Sabtu (pertanyaan ke sesama guru, tanpa promosi, ditutup "drop di komen ya 😊"). Pembanding: guru to guru tunggal (28 Nov 190, 29 Nov 843, 3 Des 145) dan 9 thread lain hari ini.
- P.S. RPP tetap di 2 thread (bukan variabel): varian E1 di 09.00 betasianin "mau LKPD praktikum indikator alami dari kulit buah naga, siap ekspor Word? Komentar RPP..."; varian E2 di 14.00 skoliosis "mengajar sistem gerak bulan ini ... LKPD 'cek postur punggungmu' plus soal HOTS-nya ... komentar RPP".
- Metrik (24–48 jam): views dan x usual slot 16.00, komentar organik slot 16.00, komentar RPP/klik otomatisasi (sebelum: 7 terpicu, 0 klik).
- Keputusan yang disiapkan: bila thread 16.00 kembali ≥1.000 views, jadikan thread format tetap untuk slot 16.00 (usulan di evaluasi mingguan 6 Des). Bila komentar organik guru tetap ≈0, audiens thread memang mayoritas orang tua, dan ajakan RPP perlu kanal lain (usulan ke Devi).
- Hasil (dinilai 6 Des 05.15 WIB, ±13 jam; nilai ulang 7 Des): **menang untuk views, kalah untuk komentar organik**. Thread kandung kemih 16.00: 1.366 views (0,7x), 10 balasan (0 komentar organik), 2 repost; replikasi 4 Des (pita suara kini 1.563, 0,8x). Dua hari berturut-turut thread 16.00 ≥1.300 views vs pertanyaan tunggal 145–843. Tetapi pertanyaan "drop di komen" ke guru tidak dijawab sama sekali (0), sama seperti 0 komentar RPP. Kesimpulan: format thread jadi format tetap slot 16.00; pembaca thread hampir tidak ada yang merespons sebagai guru → audiens/jangkauan ke guru adalah masalahnya (lihat eksperimen 6 Des). P.S. E1 betasianin 1.244 (0,7x), E2 skoliosis 1.136 (0,6x): 0 komentar RPP.

### 4 Des 2026: format slot 16.00 (postingan tunggal soft selling → thread 11 bagian bertema guru dengan ajakan RPP)
- Hipotesis: slot 16.00 lemah (0,1–0,3x, 135–840 views) karena postingan tunggal huruf kecil tidak didorong algoritma seperti thread, dan ajakan RPP tidak terlihat karena hanya dibaca ±300 orang. Thread 11 bagian dengan narator tubuh yang dekat dengan guru (pita suara yang habis setiap Jumat) dan ajakan soft selling di akhir bagian 10 akan mendapat views setara thread biasa (≥1.000, ≥0,5x) dan memancing minimal 1 komentar RPP karena pembacanya guru.
- Variabel: format slot 16.00 saja (soft selling Jumat tetap, isi ajakan sama dengan aturan soft selling: Devi yang membuat alat, RPP/LKPD/soal HOTS, ekspor Word, preview gratis, "Komentar RPP"). Pembanding: soft selling tunggal 16.00 sebelumnya (25 Nov 358, 27 Nov 425, 2 Des 256: rata-rata 346, 0 komentar RPP) dan 9 thread lain hari ini. P.S. RPP di 2 thread lain (09.00 epiglotis/tersedak, 14.00 geraham permanen) tetap gaya topikal ("mau dibantu bikin LKPD ... plus soal HOTS-nya?") sebagai pembanding letak/format, bukan variabel baru.
- Metrik (48 jam): views dan x usual slot 16.00, komentar RPP dan klik otomatisasi (sebelum: 7 terpicu, 0 klik, terakhir 26 Nov), komentar organik.
- Keputusan yang disiapkan: bila thread 16.00 ≥1.000 views tetapi tetap 0 komentar RPP, masalahnya bukan jangkauan melainkan ajakan/audiens: uji ajakan di bagian 1 tidak boleh (aturan), jadi usulkan ke Devi cara lain (mis. postingan khusus guru dengan pertanyaan + otomatisasi kata kunci yang lebih ringan seperti "LKPD", atau pin komentar). Bila views naik, pertahankan format thread guru untuk slot 16.00 di hari Senin/Rabu/Jumat.
- Hasil (dinilai 5 Des 05.15 WIB, ±20 jam; nilai ulang 6 Des): **menang untuk views, kalah/belum jelas untuk komentar RPP**. Thread pita suara 16.00: 1.531 views (0,9x), 10 balasan (0 komentar organik), 1 share, vs soft selling tunggal sebelumnya rata-rata 346 (4,4 kali lipat). Komentar RPP: 0 baru (otomatisasi tetap 7 terpicu, 7 terkirim, 0 klik; terakhir 26 Nov). P.S. D1 tersedak 1.586 (1,0x), D2 geraham 1.992 (1,2x, 6 komentar organik, bukan RPP). Kesimpulan sementara: format thread menyelesaikan masalah jangkauan slot 16.00, tetapi ajakan RPP tetap tidak dijawab walau dibaca ±1.500 orang → masalahnya audiens/ajakan, bukan jangkauan.

### 3 Des 2026: replikasi P.S. terkait topik, kini dikaitkan dengan materi pelajaran
- Hipotesis: data 2 Des baru ±20 jam dan hanya 2 thread, jadi belum cukup. Bila P.S. yang menyebut materi pelajaran yang sedang diajarkan (sistem pernapasan, kelarutan) dan menawarkan LKPD/soal HOTS-nya tetap 0 komentar RPP setelah 4 thread dalam 2 hari, maka masalahnya bukan bunyi P.S., melainkan letak (bagian 10 jarang dibaca) atau audiens (pembaca thread lebih banyak orang tua daripada guru).
- Variabel: bunyi P.S. saja (letak tetap akhir bagian 10, tetap 2 thread, slot sama dengan 2 Des: 09.00 dan 14.00). Varian C1 di 09.00 Alveolus/kipas: "cerita ini nyambung ke materi sistem pernapasan. Mau bikin LKPD atau soal HOTS-nya tanpa mulai dari nol? Komentar RPP...". Varian C2 di 14.00 Kapsaisin: "Pedas ini bisa jadi praktikum kelarutan yang seru (air vs susu). Mau susun LKPD-nya lebih cepat? Komentar RPP...".
- Pembanding: P.S. generik 29 Nov (0 komentar RPP), varian A/B 2 Des, dan 7 thread lain hari ini tanpa P.S.
- Metrik: komentar RPP dan klik otomatisasi dalam 48 jam (stat sebelum: 7 terpicu, 0 klik), x usual views 09.00 dan 14.00 vs median thread hari ini.
- Keputusan yang disiapkan: bila 2 Des + 3 Des total tetap 0 komentar RPP, run 4 Des menguji LETAK (P.S. dipindah ke bagian 11 pada 1 thread) atau format slot 16.00 (thread guru dengan P.S.), bukan bunyi lagi.
- Hasil (dinilai 4 Des 05.10 WIB, ±20 jam; digabung dengan 2 Des ±44 jam): **kalah** untuk variabel bunyi P.S. 0 komentar RPP baru, 0 klik otomatisasi (tetap 7 terpicu, 7 terkirim, 0 klik; terakhir 26 Nov). Views: C1 alveolus 1.527 (0,7x), C2 kapsaisin 1.143 (0,5x) vs median thread hari itu 1.970. Total 4 thread P.S. topikal dalam 2 hari = 0 komentar RPP. Kesimpulan: mengganti bunyi P.S. tidak cukup; variabel berikutnya format/letak (lihat 4 Des).

### 2 Des 2026: bunyi P.S. RPP dikaitkan dengan topik thread
- Hipotesis: P.S. generik ("waktunya habis di administrasi") tidak memicu komentar RPP karena tidak menawarkan sesuatu yang konkret. P.S. yang menawarkan hasil spesifik dari topik thread itu (contoh soal HOTS / LKPD tentang topik ini) akan memancing minimal 1 komentar RPP.
- Variabel: bunyi P.S. (letak tetap di akhir bagian 10, jumlah tetap 2 thread). Varian A "mau contoh soal HOTS tentang jamur dan aflatoksin seperti cerita ini? Komentar RPP..." di 09.00 (aflatoksin). Varian B "Kalau Bapak/Ibu mau bikin LKPD dari topik ini (zat pertahanan pada tumbuhan), komentar RPP..." di 14.00 (singkong).
- Pembanding: baseline 29 Nov (P.S. generik di 09.00 dan 14.00: 0 komentar RPP, x usual 1,4x) dan 7 thread lain hari ini tanpa P.S. (untuk memastikan P.S. tidak menekan views).
- Metrik: komentar RPP dan klik otomatisasi dalam 48 jam (stat sebelum: 7 terpicu, 0 klik), x usual views 09.00 dan 14.00 dibanding median thread hari ini, komentar organik.
- Hasil akhir (dinilai 4 Des, ±44 jam): **kalah**. 0 komentar RPP, 0 klik; aflatoksin 1.416 (0,6x), singkong 1.733 (0,8x) vs median hari itu 1.639.
- Hasil sementara (dinilai 3 Des 05.10 WIB, metrik baru ±20 jam): **belum jelas, cenderung kalah**. 0 komentar RPP baru dan 0 klik (otomatisasi tetap 7 terpicu, 7 terkirim, 0 klik; terakhir 26 Nov). Views: varian A aflatoksin 1.380 (0,6x) dan varian B singkong 1.709 (0,7x) vs median thread hari itu 1.631; P.S. tidak tampak menekan views. Nilai ulang 4 Des (48 jam) bersama replikasi 3 Des.

### 29 Nov 2026: baseline (bukan eksperimen)
- Kondisi awal sebelum eksperimen dimulai. P.S. RPP versi standar ("Buat Bapak/Ibu guru yang waktunya habis di administrasi...") di 09.00 (tungau debu) dan 14.00 (telinga setelah renang). Slot 16.00 = pertanyaan guru to guru (Minggu).
- Metrik acuan: komentar RPP total 7, klik 0; slot 16.00 rata-rata ±300 views.
- Hasil (dinilai 2 Des, run 30 Nov dan 1 Des tidak berjalan): P.S. standar di 09.00 (tungau debu 3.614, 1,4x) dan 14.00 (telinga renang 3.508, 1,4x) tidak menurunkan views (setara median hari itu), tetapi 0 komentar RPP baru dan 0 klik. Kesimpulan: bunyi P.S. generik tidak memicu aksi; uji varian yang terkait topik.

## Evaluasi mingguan

### Minggu 13 Des 2026 (data 6–12 Des; metrik 12 Des baru ±13–22 jam)
- Followers: 76.329 (5 Des) → 76.586 (12 Des), +257; naik setiap hari sejak 4 Des (terbesar +85 pada 8 Des, hari tiga outlier).
- Views: 70 postingan tugas (7 hari terisi, tidak ada hari kosong) total 817.109, rata-rata 11.673, median 1.894, rata-rata tanpa 5 outlier >20x median 4.649. Minggu sebelumnya (29 Nov–5 Des, 50 postingan, 30 Nov dan 1 Des kosong; metrik kini lebih matang): total 293.430, rata-rata 5.869, median 1.779, tanpa outlier 3.051. Total ±2,8 kali, median +6%, rata-rata non-outlier +52%. Views akun Tebar 5–11 Des 2,20 jt vs 592 rb minggu sebelumnya (±3,7 kali).
- Median per jenis hook (views; x usual Tebar mengecil sejak baseline terdongkrak outlier): label dibalik + larangan 2.010 (n=55, 0,9x, kelima outlier >20x kecuali merkuri); PENGUMUMAN 1.652 (n=8, 1,0x; merkuri 72 rb, rebung 23 rb, sisanya 926–9.843); slot 16.00 1.257 (n=7: guru/sekolah 926–1.670, rumah/orang tua 1.894–6.316); BAPAK/IBU GURU tidak dipakai.
- Median per kelompok topik (views): tidur 40.705 (n=2: gerakan ritmis 80 rb, mimpi buruk 1.146); bayi/balita, umumnya "bukan salah bunda" 2.596 (n=22; maks mengeden 58 rb, lidah putih 35 rb, kulup 29,6 rb, bayi kuning 22 rb, gumoh 21,5 rb); kulit 2.065 (n=3); kegawatan disangka sepele 1.894 (n=15; torsio 223 rb, pincang 81 rb, sisanya ±1–6 rb); mitos/racun pangan 1.893 (n=3); infeksi musim hujan 1.733 (n=3); keselamatan rumah 1.356 (n=6); murid/sekolah 1.305 (n=13; maks gigi copot 16 rb); guru 1.257 (n=3).
- Median per slot (views): 07 1.893; 08 1.808; 09 1.305 (slot P.S.); 10 2.010; 11 4.872; 12 1.765 (jembatan IG); 13 4.333 (jembatan IG, maks torsio); 14 2.003 (slot P.S.); 15 1.573 (maks pincang 81 rb, kulup 29,6 rb); 16 1.257.
- Eksperimen minggu ini: 6 Des topic tag "Guru" di 16.00 → kalah; 7 Des P.S. di thread berumus kuat → belum jelas, cenderung kalah; 8 Des P.S. di dua thread kuat → kalah (54.905 views, 0 RPP; eksperimen P.S. dihentikan); 9 Des label dibalik anak sekolah di 16.00 → kalah; 10 Des PENGUMUMAN keselamatan di 16.00 → kalah; 11 Des topik rumah/orang tua di 16.00 → menang (kini 6.316); 12 Des replikasi (Retina) → belum jelas (1.894).
- Komentar RPP: 0 baru minggu ini (total tetap 7 terpicu, 7 terkirim, 0 klik; terakhir 26 Nov, 17 hari). Klik akun 7 hari: 2 (5–6 Des), 0 sejak 7 Des. Sejak 29 Nov: ±26 thread ber-P.S. dengan bunyi berbeda-beda + 5 postingan soft selling 16.00 = 0 komentar RPP, termasuk P.S. yang dibaca ±52 rb orang (8 Des).
- **Usulan cara lain untuk ajakan RPP (wajib disampaikan ke Devi, kedua kalinya)**: varian P.S. sudah lebih dari 7 hari tetap 0, jadi di Threads ajakan "komentar RPP" tidak bekerja. Usulan yang butuh keputusan Devi: (a) pindahkan ajakan utama ke IG @ipadevpro lewat otomatisasi komentar-ke-DM Tebar ("RPP" atau "LKPD") di carousel Seri Jangan Dulu, yang pembacanya lebih banyak guru; (b) ganti tawaran di Threads menjadi bahan gratis spesifik dengan kata kunci baru (mis. "komentar LKPD" → LKPD contoh topik thread itu, lalu link generator) lewat otomatisasi baru; (c) pasang link preview di bio/postingan tersemat Threads dan izinkan P.S. di thread orang tua diganti ajakan follow, karena pembaca thread bayi/kegawatan mayoritas orang tua, bukan guru.
- Keputusan untuk minggu depan (berlaku untuk run 14–19 Des dalam batas aturan prompt):
  1. Perbanyak bayi/balita + "bukan salah bunda" + larangan kebiasaan rumahan yang sangat umum (koin, gurita, bedak, air sirih, kerok, urut): minimal 4 dari 9 thread, ditambah 2 kegawatan disangka sepele ("masuk angin", "cengeng"). Taruh calon terkuat di 11.00, 13.00, dan 15.00 (median dan outlier tertinggi), bukan hanya 12.00.
  2. Kurangi topik murid/sekolah menjadi tepat 2 per hari, yaitu thread pembawa P.S. RPP (09.00 dan 14.00). PENGUMUMAN tetap 1 per hari di 07.00, dengan syarat ada cara membersihkan/mengolah keliru yang sangat umum.
  3. Slot 16.00 tetap thread 11 bagian bertopik rumah/orang tua (bukan tubuh guru/sekolah) dengan soft selling atau pertanyaan guru di bagian 10; eksperimen 13 Des menentukan apakah ini menjadi bawaan. Eksperimen berikutnya beralih ke slot jam untuk thread terkuat (11.00/15.00 vs 12.00) bila slot 16.00 sudah jelas.

### Minggu 6 Des 2026 (data 29 Nov–5 Des; metrik 5 Des baru ±13–22 jam)
- Followers: 76.354 (28 Nov) → 76.327 (5 Des), −27. Turun pelan tiap hari sampai 76.300 (4 Des), lalu +27 pada 5 Des (hari dua outlier).
- Views: 50 postingan tugas (5 hari terisi; 30 Nov dan 1 Des kosong) total 259.961, rata-rata 5.199, median 1.776, rata-rata tanpa outlier >20x 3.027. Minggu sebelumnya (22–28 Nov, 50 postingan): total 414.459, rata-rata 8.289, median 1.349, tanpa outlier 1.684. Total turun karena outlier minggu lalu lebih besar (Masseter, bau mulut), tetapi median naik ±32% dan rata-rata non-outlier naik ±80%. Views akun Tebar 28 Nov–4 Des 917 rb (−6%).
- Median x usual per jenis hook: label dibalik + larangan 1,15x (n=30, termasuk ketiga outlier); PENGUMUMAN 0,8x (n=11, maks 1,4x); lainnya 0,9x (n=4); BAPAK/IBU GURU tidak dipakai minggu ini (sebelumnya 0,5–1,5x); slot 16.00 0,3x (n=5: tunggal 0,1–0,3x, thread 0,7–0,8x).
- Median per kelompok topik: tidur/bangun tidur 13,7x (n=5: salah bantal 0,4, kipas 0,9, menendang selimut 13,7, rewel tidur siang 27,8, kepala peyang 34,4); kulit 1,15x (n=12, maks bibir pecah 13,6x); mitos dapur/makanan 0,95x (n=10, maks 1,4x); P3K/infeksi/lainnya 0,95x (n=10); gigi/mulut 0,8x (n=5); pubertas/remaja 0,6x (n=3); guru 0,3x (n=5). Bayi (peyang 34,4x, madu 1,4x, kerak susu 1,2x, kaki O 0,8x) campuran: meledak bila ada unsur tidur.
- Median per slot: 07 1,0x; 08 0,8x; 09 0,9x; 10 0,8x; 11 0,9x (maks 34,4x); 12 1,5x; 13 1,2x (maks 27,8x); 14 1,1x; 15 1,3x (maks 13,6x); 16 0,3x.
- Eksperimen minggu ini: 2 Des bunyi P.S. topikal → kalah; 3 Des P.S. + materi pelajaran → kalah; 4 Des slot 16.00 jadi thread + soft selling → menang (views ×4,4), kalah (RPP 0); 5 Des replikasi thread 16.00 non-promosi → menang (views), kalah (0 komentar organik).
- Komentar RPP: 0 baru minggu ini (total tetap 7 terpicu, 7 terkirim, 0 klik; terakhir 26 Nov). Klik akun 7 hari: 2. Sudah 12 thread ber-P.S. dengan 7 bunyi berbeda + 1 thread soft selling 16.00 tanpa satu komentar RPP.
- **Usulan cara lain untuk ajakan RPP (wajib disampaikan ke Devi)**: (a) pindahkan ajakan utama ke kanal yang audiensnya guru: IG @ipadevpro (carousel Seri Jangan Dulu + otomatisasi komentar-ke-DM "RPP" di Tebar) atau grup/komunitas guru; (b) ganti tawaran menjadi bahan gratis yang langsung berguna (mis. "komentar LKPD" → satu LKPD contoh topik itu) dengan otomatisasi kata kunci baru, karena "RPP" mungkin terasa seperti jualan; (c) di Threads, uji topic tag "Guru" (mulai 6 Des) sebelum menyimpulkan audiens guru memang tidak ada. Perubahan (a) dan (b) butuh keputusan Devi (otomatisasi baru/link).
- Keputusan untuk minggu depan (berlaku untuk run 7–12 Des dalam batas aturan prompt):
  1. Perbanyak tidur/bangun tidur (anak dan bayi) dengan label dibalik + larangan cara rumahan: minimal 3 dari 9 thread per hari, ditaruh di 11.00–15.00 dan di slot jembatan IG.
  2. Kurangi PENGUMUMAN tentang zat/makanan: maksimal 1 per hari (07.00). Slot 16.00 tetap thread 11 bagian bertema guru (format tetap, bukan lagi eksperimen).
  3. Eksperimen dilanjutkan pada jangkauan ke guru: topic tag "Guru" di slot 16.00 (6 Des), lalu bila hasilnya jelas, uji topic tag di thread ber-P.S. RPP. Berhenti mengganti bunyi P.S. (sudah terbukti tidak berpengaruh).

## Log harian

### 13 Des 2026 (Minggu)
- Followers Threads 76.586 (12 Des; +4 dari 76.582 kemarin, +257 dalam 7 hari dari 76.329). Naik delapan hari berturut-turut sejak 4 Des, tetapi kenaikan kemarin kecil.
- 7 hari (6–12 Des): 70 postingan tugas (tidak ada hari kosong), total 817.109, rata-rata 11.673 views (median 1.894); tanpa 5 outlier >20x median: 4.649. Views akun Tebar 5–11 Des 2,20 jt (±3,7 kali dari 592 rb). Klik akun 7 hari: 2 (0 sejak 7 Des). Tidak ada postingan affiliate menit :30 di data.
- Top 3 (7 hari, views): torsio testis 223.229 (134x, 1.197 share); pincang setelah pilek 81.023; gerakan ritmis tidur 80.264.
- Kemarin (12 Des, ±13–22 jam): rata-rata 4.771, median 1.610; tidak ada outlier >20x (kulup 14,3x); tanpa kulup: 2.012. Top 3: kulup/fimosis fisiologis 29.604 (15.00, 34 komentar organik, 29 repost, 136 share); hair tourniquet (jembatan IG) 4.989 (13.00); croup 4.872 (11.00, 13 share). Bottom 3: ion natrium/dehidrasi diare 286 (10.00, anomali; mungkin distribusi tertahan); ganglia basal/gagap (P.S. L2) 671 (14.00); apendisitis (jembatan IG) 1.051 (12.00). Lainnya: hemoglobin (P.S. L1) 1.125, PENGUMUMAN minyak tanah di botol air mineral 1.411, stenosis pilorus 1.808, Retina (eksperimen 16.00) 1.894.
- Soft selling vs biasa: tidak ada soft selling kemarin (Sabtu). Soft selling terakhir (Sel Beta 16.00, 11 Des) kini 6.316 vs median thread 7 hari 1.894 (±3,3 kali), 0 komentar RPP. Thread P.S. kemarin: L1 1.125, L2 671 (keduanya di bawah median hari itu).
- Otomatisasi komentar RPP: total 7 terpicu, 7 terkirim, 0 klik; tidak ada yang baru sejak 26 Nov (17 hari).
- Hasil eksperimen kemarin (replikasi topik rumah/orang tua di 16.00, Retina): belum jelas (1.894, di atas median hari itu, di bawah ambang 3.800).
- Eksperimen hari ini: replikasi ketiga di 16.00 dengan rumus terkuat minggu ini (Cincin Umbilikus/pusar bodong, jangan koin/gurita), pertanyaan guru Minggu di bagian 10.
- Evaluasi mingguan ditulis (lihat bagian Evaluasi mingguan): bayi/balita "bukan salah bunda" median tertinggi (2.596, n=22), murid/sekolah terendah (1.305, n=13); usulan RPP disampaikan ulang ke Devi.
- Pelajaran: dua thread "bagian tubuh pribadi + bukan salah bunda/bukan masuk angin" (torsio, kulup) masuk top 7 hari; hari ini diulang dengan testis tidak turun ("jangan tunggu sunat") di 13.00. Kegawatan disangka sepele dipakai 3 kali (stang sepeda, meningitis, muntah hijau). Topik sekolah dibatasi pada 2 thread P.S.
- Postingan terjadwal (Tebar, semua thread 11 bagian):
  - 07.00 Gas Klorin, pemutih jangan dicampur pembersih toilet/karbol, kamar mandi berbau menyengat jangan ditutup rapat (PENGUMUMAN)
  - 08.00 Amonia, pantat bayi merah bukan karena bunda jorok, jangan bedak tebal/tisu basah berparfum (dermatitis popok)
  - 09.00 Imunoglobulin E, murid bibir bengkak + sesak setelah jajan kacang bukan masuk angin, jangan cuma minyak kayu putih di UKS (anafilaksis) (**P.S. RPP varian M1: "materi sistem imun atau P3K, contoh soal HOTS 'apa yang kamu lakukan bila temanmu sesak setelah jajan'"**)
  - 10.00 Limpa, perut terkena stang sepeda bukan cengeng, jangan diurut (cedera stang/trauma tumpul perut)
  - 11.00 Selaput Otak, demam + sakit kepala + muntah + leher kaku bukan masuk angin berat, jangan dikerok lalu ditunggu pagi (meningitis)
  - 12.00 Cairan Empedu, bayi muntah hijau bukan masuk angin/karena bunda makan sayur, jangan dikerok/diurut (muntah bilier, volvulus) (**jembatan IG**)
  - 13.00 Gubernakulum, kantong buah zakar kosong sebelah bukan karena bunda kurang gizi, jangan tunggu sunat (kriptorkismus) (**jembatan IG**)
  - 14.00 Korteks Motorik Kanan, anak menulis tangan kiri bukan nakal, jangan dipukul/diikat (kidal) (**P.S. RPP varian M2: "LKPD menulis ramah murid kidal / pembelajaran berdiferensiasi"**)
  - 15.00 Pembuluh Darah Konjungtiva, mata merah darah setelah batuk keras bukan "pecah"/santet, jangan tetes ASI/air sirih (perdarahan subkonjungtiva)
  - 16.00 **EKSPERIMEN** Cincin Umbilikus, pusar menonjol bukan karena gurita kurang kencang, jangan ditempel koin/diikat (hernia umbilikalis) (**pertanyaan guru Minggu tanpa promosi di akhir bagian 10**)

### 12 Des 2026 (Sabtu)
- Followers Threads 76.581 (11 Des; +28 dari 76.553 kemarin, +281 dalam 7 hari dari 76.300). Naik tujuh hari berturut-turut sejak 4 Des.
- 7 hari (4–11 Des): 80 postingan tugas (tidak ada hari kosong), total 954.329, rata-rata 11.929 views (median 1.904); tanpa 7 outlier >20x median: 4.193. Views akun Tebar 4–10 Des 2,09 jt (+268% dari 567 rb). Klik akun 7 hari: 2 (0 sejak 7 Des). Tidak ada postingan affiliate menit :30 di data.
- Top 3 (7 hari, views): torsio testis 210.143 (117,7x, 1.096 share); pincang setelah pilek 80.975; gerakan ritmis tidur 80.156.
- Kemarin (11 Des, ±13–22 jam): rata-rata 1.922, median 1.308; tanpa Sel Beta: 1.563. Top 3: Sel Beta/diabetes tipe 1 (eksperimen 16.00) 5.153 (2,9x); glomerulus/GNA 4.345 (11.00, 2,4x, 5 repost); intususepsi (jembatan IG) 1.634 (12.00). Bottom 3: Akson/gegar otak (P.S. K1) 784 (09.00); disleksia (P.S. K2) 904 (14.00); PENGUMUMAN biji jarak pagar 1.048 (10.00). Lainnya: PENGUMUMAN karbon monoksida 1.287, sinus etmoid 1.308, Kawasaki 1.309, hidrokel (jembatan IG) 1.451.
- Soft selling vs biasa: thread soft selling Jumat (Sel Beta 16.00) 5.153 vs median thread hari itu 1.308 (±3,9 kali), pertama kalinya postingan soft selling jadi teratas harian; tetap 0 komentar RPP. Thread P.S.: K1 784, K2 904 (keduanya terbawah).
- Otomatisasi komentar RPP: total 7 terpicu, 7 terkirim, 0 klik; tidak ada yang baru sejak 26 Nov (16 hari). 24 thread ber-P.S. + 4 thread soft selling 16.00 = 0 komentar RPP.
- Hasil eksperimen kemarin (topik rumah/orang tua di 16.00): menang, perlu konfirmasi (5.153, teratas harian).
- Eksperimen hari ini: replikasi topik rumah/orang tua berumus pemenang di 16.00 (Retina/leukokoria), pertanyaan guru Sabtu di bagian 10.
- Pelajaran: jam 16.00 tidak "mati"; isinya yang menentukan. Dua teratas kemarin sama-sama perubahan pipis yang disangka sepele (cacingan, kurang minum). Hari ini rumus kegawatan disangka sepele + larangan kerok/urut diulang (apendisitis 12.00, croup 11.00, hair tourniquet 13.00) dan PENGUMUMAN keselamatan dipertahankan 1 kali (07.00 minyak tanah di botol air mineral, salah kaprah yang sangat umum). Topik baru lebih banyak bayi + "bukan salah bunda" (stenosis pilorus, kulup).
- Postingan terjadwal (Tebar, semua thread 11 bagian):
  - 07.00 Hidrokarbon, minyak tanah/bensin/tiner jangan di botol air mineral, jangan dipancing muntah/dicekoki susu (PENGUMUMAN)
  - 08.00 Otot Pilorus, bayi muntah menyembur lalu lapar lagi bukan karena bunda salah menyusui, jangan ganti susu/air tajin (stenosis pilorus)
  - 09.00 Hemoglobin, murid pucat dan mengantuk bukan malas, jangan dihukum lari (anemia defisiensi besi) (**P.S. RPP varian L1: "mengajar sistem peredaran darah, LKPD cek label zat besi + soal HOTS, ekspor Word"**)
  - 10.00 Ion Natrium, diare + mata cekung bukan masuk angin perut, jangan dipuasakan/teh pahit/dikerok (dehidrasi, oralit + zinc)
  - 11.00 Virus Parainfluenza, batuk menggonggong + "ngik" tengah malam bukan batuk pilek biasa, jangan baskom air mendidih/balsem (croup)
  - 12.00 Usus Buntu, nyeri pusar pindah ke kanan bawah bukan masuk angin, jangan dikerok/diurut (apendisitis) (**jembatan IG**)
  - 13.00 Sehelai Rambut, bayi menangis tak bisa ditenangkan bukan selalu kolik/ketempelan, buka kaus kakinya (hair tourniquet) (**jembatan IG**)
  - 14.00 Ganglia Basal, murid tersendat bicara bukan gugup, jangan dipotong/"ulang pelan-pelan" (gagap perkembangan) (**P.S. RPP varian L2: "presentasi/diskusi kelompok, LKPD dengan pilihan cara menyampaikan hasil kerja"**)
  - 15.00 Kulup, menggelembung saat pipis bukan karena bunda salah membersihkan, jangan ditarik paksa (fimosis fisiologis)
  - 16.00 **EKSPERIMEN** Retina, pupil putih di foto lampu kilat bukan sekadar efek kamera, jangan air sirih (leukokoria) (**pertanyaan guru Sabtu tanpa promosi di akhir bagian 10**)

### 11 Des 2026 (Jumat)
- Followers Threads 76.548 (10 Des; +30 dari 76.518 kemarin, +235 dalam 7 hari dari 76.313). Naik enam hari berturut-turut sejak 76.300 (4 Des), +248.
- 7 hari (3–10 Des): 80 postingan tugas (tidak ada hari kosong), total 867.327, rata-rata 10.842 views (median 1.991); tanpa 7 outlier >20x median: 4.182. Views akun Tebar 3–9 Des 1,86 jt (+79% dari 882 rb). Klik akun 7 hari: 3 (0 pada 7–9 Des). Tidak ada postingan affiliate menit :30 di data.
- Top 3 (7 hari, views): torsio testis 124.955 (43,9x); pincang setelah pilek 80.813; gerakan ritmis tidur 80.038.
- Kemarin (10 Des, ±13–22 jam): rata-rata 14.978, median 2.015; tanpa torsio: 2.758. Top 3: torsio testis (Tali Sperma) 124.955 (13.00 jembatan IG, 45 komentar organik, 158 repost, 460 share); PENGUMUMAN baterai kancing 9.580 (07.00, 35 share); Leptospira (P.S. J2) 4.057 (14.00, 9 repost). Bottom 3: frenulum lidah bayi 710 (08.00); PENGUMUMAN spiritus (eksperimen 16.00) 884; ubun-ubun berdenyut 1.506 (10.00). Lainnya: bronkus (P.S. J1) 2.336, menggigil saat demam 2.464, DBD fase kritis (jembatan IG) 1.694, rabies 1.591.
- Soft selling vs biasa: tidak ada soft selling kemarin (Kamis). Thread soft selling terakhir (Talamus, 9 Des) 963 vs median thread 7 hari 1.991 (±0,5 kali). Thread P.S. kemarin: J1 2.336, J2 4.057 (keduanya di atas median hari itu).
- Otomatisasi komentar RPP: total 7 terpicu, 7 terkirim, 0 klik; tidak ada yang baru sejak 26 Nov (15 hari). 22 thread ber-P.S. + 3 thread soft selling 16.00 = 0 komentar RPP.
- Hasil eksperimen kemarin (PENGUMUMAN keselamatan di 16.00): kalah (884; tiga jenis hook di 16.00 semuanya <1.700).
- Eksperimen hari ini: topik/audiens slot 16.00 (Sel Beta, diabetes tipe 1 "bukan cacingan", topik rumah/orang tua) dengan soft selling Jumat di bagian 10.
- Pelajaran: rumus terkuat minggu ini adalah kegawatan yang disangka keluhan sepele ("masuk angin", "manja", "kembung") + larangan kerok/urut + langkah jelas ke IGD; torsio (bagian tubuh yang membuat anak malu bicara) jadi rekor share. Hari ini rumus itu dipakai di intususepsi (12.00), hidrokel/hernia "turun berok" (13.00, padanan torsio untuk bayi laki-laki), selulitis mata setelah pilek (08.00, padanan "setelah pilek"), dan diabetes tipe 1 "bukan cacingan" (16.00). PENGUMUMAN keselamatan 2 kali (07.00 karbon monoksida sebagai pola pemenang, 10.00 biji jarak pagar sebagai topik baru).
- Postingan terjadwal (Tebar, semua thread 11 bagian):
  - 07.00 Karbon Monoksida, genset/arang/mesin mobil jangan di ruangan tertutup, jangan minyak kayu putih lalu tidur (PENGUMUMAN)
  - 08.00 Sinus Etmoid, kelopak bengkak merah setelah pilek bukan selalu bintitan, jangan daun sirih/bawang/dipencet
  - 09.00 Akson, murid pusing-mual setelah kepala terbentur saat olahraga bukan lebay, jangan lanjut main/diurut (**P.S. RPP varian K1: "guru PJOK atau wali kelas, materi keselamatan saat berolahraga"**)
  - 10.00 Ester Forbol, biji jarak pagar bukan kacang, jangan air sabun/minyak goreng (PENGUMUMAN)
  - 11.00 Glomerulus, pipis seperti teh + wajah sembap setelah radang tenggorokan bukan kurang minum, jangan jamu peluruh kencing
  - 12.00 Usus Halus, balita menangis hilang-timbul sambil menekuk kaki bukan kembung, jangan diurut/dikerok (intususepsi) (**jembatan IG**)
  - 13.00 Prosesus Vaginalis, buah zakar bayi membesar sebelah bukan karena kebanyakan menangis/"turun berok", jangan diurut/diikat kain (**jembatan IG**)
  - 14.00 Korteks Temporoparietal Kiri, murid kelas atas terbata-bata membaca bukan malas/bodoh, jangan hukuman menulis seratus kali (disleksia) (**P.S. RPP varian K2: "pembelajaran berdiferensiasi, contoh LKPD instruksi pendek dan bertahap"**)
  - 15.00 Arteri Koroner, demam lima hari + mata merah + bibir pecah bukan sekadar campak, jangan cuma ganti obat panas (Kawasaki)
  - 16.00 **EKSPERIMEN** Sel Beta, sering pipis + haus + makin kurus bukan cacingan, jangan cuma obat cacing/kurangi minum (diabetes tipe 1) (**soft selling Jumat di akhir bagian 10: "p.s. guru to guru: jumat sore begini, akhir pekan sering kepotong RPP minggu depan ya ... komentar RPP 😊"**)

### 10 Des 2026 (Kamis)
- Followers Threads 76.516 (9 Des; +40 dari 76.476 kemarin, +191 dalam 7 hari dari 76.325). Naik lima hari berturut-turut sejak 76.300 (4 Des), +216.
- 7 hari (2–9 Des): 80 postingan tugas (tidak ada hari kosong), rata-rata 9.058 views (median 1.913, total 724.614); tanpa 6 outlier >20x median: 3.996. Views akun Tebar 2–8 Des 1,54 jt (+58% dari 893 rb). Klik akun 7 hari: 3 (0 pada 7–8 Des). Tidak ada postingan affiliate menit :30 di data.
- Top 3 (7 hari, views): pincang setelah pilek 80.326; gerakan ritmis tidur balita 79.808; kepala peyang 75.376. (Angka x usual Tebar kini mengecil karena baseline terdongkrak outlier, lihat Analisis pola.)
- Kemarin (9 Des, ±13–22 jam): rata-rata 7.926, median 1.711; tanpa merkuri: 1.592. Top 3: PENGUMUMAN merkuri 64.937 (07.00, 70 komentar organik, 151 repost, 130 share); kolik sore (jembatan IG) 2.374 (12.00); balita menahan napas 2.159 (11.00). Bottom 3: Talamus (eksperimen 16.00) 920; pulled elbow (jembatan IG) 1.090 (13.00); akrosianosis bayi 1.122 (08.00). Lainnya: dasar kuku (P.S. I1) 1.279, eritema toksikum 1.914, racun bulu ulat (P.S. I2) 1.960, roseola 1.508.
- Soft selling vs biasa: thread soft selling Rabu (Talamus 16.00) 920 vs median thread hari itu 1.711 (±0,5 kali). Thread P.S. kemarin: I1 1.279, I2 1.960.
- Otomatisasi komentar RPP: total 7 terpicu, 7 terkirim, 0 klik; tidak ada yang baru sejak 26 Nov (14 hari). 20 thread ber-P.S. + 3 thread soft selling 16.00 = 0 komentar RPP.
- Hasil eksperimen kemarin (rumus label dibalik anak di slot 16.00): kalah (920 vs median 16.00 1.486).
- Eksperimen hari ini: jenis hook PENGUMUMAN keselamatan di slot 16.00 (Uap Metanol/spiritus), pertanyaan guru Kamis di bagian 10.
- Pelajaran: PENGUMUMAN bahaya tersembunyi di rumah + larangan cara membersihkan/mengolah yang keliru kini 2 dari 3 meledak (rebung, merkuri). Hari ini PENGUMUMAN dipakai 2 kali (07.00 baterai kancing sebagai pola pemenang, 16.00 spiritus sebagai eksperimen). Sisa thread memakai label dibalik + larangan dengan tema kegawatan yang sering disangka sepele (DBD fase kritis, torsio testis, leptospirosis setelah banjir, rabies), relevan musim hujan.
- Postingan terjadwal (Tebar, semua thread 11 bagian):
  - 07.00 Ion Hidroksida, baterai kancing tertelan jangan ditunggu keluar sendiri, jangan dipancing muntah (PENGUMUMAN)
  - 08.00 Frenulum Lidah, tongue-tie bayi bukan karena bundanya ngidam, jangan digunting sendiri/digosok garam
  - 09.00 Bronkus, murid batuk-mengi setelah lari bukan malas, jangan disuruh lari lagi (**P.S. RPP varian J1: "guru PJOK/IPA, LKPD 'napas sebelum dan sesudah lari' plus soal HOTS"**)
  - 10.00 Ubun-ubun Besar, ubun-ubun berdenyut bukan tanda sakit, jangan parutan bawang/ditekan
  - 11.00 Otot Rangka, menggigil saat demam bukan step/kesurupan, jangan tiga selimut tebal/air es
  - 12.00 Plasma Darah, demam turun hari ke-3/4 bukan selalu sembuh dari DBD, jangan langsung sekolah/hanya jus jambu (**jembatan IG**)
  - 13.00 Tali Sperma, anak laki-laki sakit perut bawah sampai muntah bukan selalu masuk angin, jangan dikerok (torsio testis) (**jembatan IG**)
  - 14.00 Leptospira, demam + betis nyeri setelah main banjir bukan kecapekan, jangan cuma diurut (**P.S. RPP varian J2: "musim hujan, kerja bakti jadi pelajaran penularan penyakit dari hewan"**)
  - 15.00 Virus Rabies, gigitan anjing/kucing bukan "cuma lecet", jangan kopi/minyak tanah/diisap
  - 16.00 **EKSPERIMEN** Uap Metanol, spiritus jangan dituang ke pembakar yang masih menyala (PENGUMUMAN; pertanyaan guru Kamis tanpa promosi di akhir bagian 10)

### 9 Des 2026 (Rabu)
- Followers Threads 76.476 (+143 dalam 7 hari dari 76.333 pada 1 Des; +81 dari 76.395 kemarin, kenaikan harian terbesar sejak 25 Nov). Naik empat hari berturut-turut sejak 76.300 (4 Des), +176.
- 7 hari (2–8 Des): 70 postingan tugas (tidak ada hari kosong), rata-rata 8.527 views (median 1.929, total 596.883); tanpa 6 outlier >20x: 3.804. Views akun Tebar 1–7 Des 1,26 jt (minggu sebelumnya 897 rb). Klik akun 7 hari: 3. Tidak ada postingan affiliate menit :30 di data.
- Top 3 (7 hari, x usual): kepala peyang 75.181 (47,1x); rewel bangun tidur siang 70.589 (40,1x); gerakan ritmis tidur balita 68.691 (37,9x).
- Kemarin (8 Des, ±13–21 jam): rata-rata 19.873, median 2.777; tanpa >20x: 3.728. Top 3: gerakan ritmis tidur 68.691 (37,9x, 36 komentar organik, 272 share) di 13.00 jembatan IG; sinovitis/pincang setelah pilek 52.045 (28,7x, 140 share) di 15.00; bayi mengeden 51.905 (28,7x, 64 komentar organik, 148 share) di 11.00 P.S. H2. Lalu gigi permanen copot 14.463 (8x, 39 share) di 09.00. Bottom 3: moluskum 1.006 (0,6x) di 14.00; kluwek PENGUMUMAN 1.276 (0,7x) di 07.00; thread guru asam lambung 1.618 (0,9x, 1 komentar organik) di 16.00. Payudara bayi 2.176 (1,2x), botak belakang (jembatan IG) 2.554 (1,4x), belekan (P.S. H1) 3.000 (1,7x).
- Soft selling vs biasa: thread soft selling terakhir (punggung guru, 7 Des) 1.069 vs median thread 7 hari 1.999 (±0,5 kali). Thread P.S. kemarin: H1 3.000, H2 51.905 (rekor jangkauan P.S.).
- Otomatisasi komentar RPP: total 7 terpicu, 7 terkirim, 0 klik; tidak ada yang baru sejak 26 Nov (13 hari). 18 thread ber-P.S. + 2 thread soft selling 16.00 = 0 komentar RPP.
- Hasil eksperimen kemarin (kedua P.S. di thread berumus kuat): kalah, ambang tercapai (gabungan 54.905 views, 0 RPP) → eksperimen P.S. di Threads dihentikan; rekomendasi pindah kanal/kata kunci ke Devi.
- Eksperimen hari ini: rumus hook pemenang di slot 16.00 (Talamus, murid menatap kosong "bukan selalu melamun") dengan soft selling Rabu di bagian 10; pembanding thread guru 16.00 sebelumnya (median 1.486).
- Pelajaran: pemicu outlier kini lebih luas dari "bayi + bukan salah bunda": gejala yang menakutkan orang tua + label dibalik + larangan cara rumahan + langkah jelas (ritmis tidur, mengeden, pincang, gigi copot). Hari ini semua 9 thread edukasi memakai gejala yang tampak mengkhawatirkan (kebiruan, kuku hitam, bintik bayi baru lahir, napas berhenti, tangis sore, lengan terkulai, gatal ulat, ruam setelah demam, tatapan kosong). Jembatan IG di 12.00 dan 13.00 (kolik, pulled elbow). PENGUMUMAN hanya 1 (07.00, merkuri: bukan pangan, menguji apakah PENGUMUMAN keselamatan rumah lebih kuat dari pangan).
- Postingan terjadwal (Tebar, semua thread 11 bagian):
  - 07.00 Merkuri, air raksa termometer pecah jangan disapu/vacuum/wastafel (PENGUMUMAN)
  - 08.00 Kapiler Ujung Jari, tangan-kaki bayi kebiruan bukan karena bundanya kurang menyelimuti, jangan balsem (akrosianosis; lihat bibir)
  - 09.00 Dasar Kuku, jari terjepit pintu kelas lalu kuku menghitam bukan ceroboh, jangan ditusuk jarum panas (**P.S. RPP varian I1: "RPP atau LKPD keselamatan di kelas (P3K jari terjepit)"**)
  - 10.00 Eosinofil, bintik merah bertitik kuning bayi baru lahir bukan karena bundanya makan telur/udang, jangan bedak tebal/minyak kayu putih
  - 11.00 Karbon Dioksida, balita menangis sampai napas berhenti dan membiru bukan sengaja mengancam, jangan disembur air/diguncang
  - 12.00 Sistem Saraf Bayi, menangis keras setiap sore bukan karena ASI encer, jangan air tajin/diguncang (kolik) (**jembatan IG**)
  - 13.00 Ligamen Anular, balita tak mau menggerakkan lengan setelah ditarik bukan manja, jangan tukang urut (pulled elbow) (**jembatan IG**)
  - 14.00 Racun Bulu Ulat, gatal perih setelah kerja bakti bukan manja, jangan digosok rambut/minyak tanah (**P.S. RPP varian I2: "bahan IPA cara hewan mempertahankan diri, RPP/LKPD/soal HOTS"**)
  - 15.00 HHV-6, ruam merah muda setelah demam turun bukan kena angin, jangan kompres alkohol/bedak tebal (roseola)
  - 16.00 **EKSPERIMEN** Talamus, murid menatap kosong beberapa detik bukan selalu melamun, jangan langsung dibentak (kejang absans) (**soft selling Rabu di akhir bagian 10: "p.s. guru to guru ... komentar RPP 😊"**)

### 8 Des 2026 (Selasa)
- Followers Threads 76.394 (+52 dalam 7 hari dari 76.342 pada 30 Nov; +39 dari 76.355 kemarin). Naik tiga hari berturut-turut sejak titik terendah 76.300 (4 Des), +94.
- 7 hari (2–7 Des; postingan tugas 30 Nov dan 1 Des tidak ada di data): 60 postingan, rata-rata 6.360 views (median 1.807); tanpa outlier >20x (peyang, rewel tidur siang, lidah putih): 3.530. Views akun Tebar 874 rb (minggu sebelumnya 905 rb). Klik akun 7 hari: 3.
- Top 3 (7 hari, x usual): kepala peyang 74.991 (47x, 87 komentar organik, 181 share); rewel bangun tidur siang 70.424 (40x, 278 share); lidah putih bayi 34.948 (23,5x).
- Kemarin (7 Des, ±13–21 jam): rata-rata 7.516, median 5.377, tidak ada >20x (hari terkuat tanpa outlier sejauh ini). Top 3: gumoh/sfingter esofagus 19.391 (13,1x, 11 komentar organik, 65 share) di 08.00; rebung/taksifilin PENGUMUMAN 16.133 (10,9x, 5 komentar organik) di 07.00; akantosis/insulin "bukan malas mandi" 14.819 (10x) di 14.00. Lalu tumbuh gigi 7.433 (5x, P.S. G1), grok-grok 7.131 (4,8x, jembatan IG). Bottom 3: punggung guru 16.00 995 (0,7x, soft selling); lebah Pramuka 1.368 (0,9x); eksim/sawar kulit 1.992 (1,3x). Bayi kalong (13.00, jembatan IG) 3.622 (2,4x).
- Soft selling vs biasa: thread soft selling 16.00 kemarin 995 vs median thread kemarin 5.377 (0,2 kali); P.S. G1 7.433, G2 2.272.
- Otomatisasi komentar RPP: total 7 terpicu, 7 terkirim, 0 klik; tidak ada yang baru sejak 26 Nov (12 hari). 16 thread ber-P.S. + 2 thread soft selling 16.00 = 0 komentar RPP.
- Hari tanpa postingan (sejak 29 Nov): 30 Nov dan 1 Des.
- Hasil eksperimen kemarin (P.S. di thread berumus kuat): belum jelas, cenderung kalah (7.433 views, 3,3 kali pembanding, tetap 0 RPP); diulang sekali hari ini.
- Eksperimen hari ini: kedua P.S. di thread bayi berumus kuat (08.00 dan 11.00); ambang keputusan 15.000 views gabungan.
- Pelajaran: 7 dari 7 thread "bayi + bukan karena bundanya..." dalam 3 hari ≥2,4x; ini rumus paling andal akun sekarang. PENGUMUMAN racun pangan tradisional (rebung) 10,9x, padahal PENGUMUMAN biasanya 0,6–1,4x; diuji ulang hari ini dengan kluwek di 07.00 (satu-satunya PENGUMUMAN, sesuai keputusan mingguan). Hari ini 5 thread bayi/balita (08, 10, 11, 12, 13), 4 berunsur tidur/bangun tidur (08, 11, 12, 13).
- Postingan terjadwal (Tebar):
  - 07.00 Ginokardin, kluwek segar tidak boleh langsung dipakai untuk rawon (PENGUMUMAN)
  - 08.00 **EKSPERIMEN** Saluran Air Mata, bayi belekan setiap bangun tidur bukan karena bundanya kurang bersih, jangan air sirih/buru-buru tetes ASI (**P.S. RPP varian H1: "Ayah/Bunda yang juga guru dan besok tetap mengajar setelah begadang"**)
  - 09.00 Ligamen Periodontal, gigi permanen copot di lapangan sekolah bukan pasti hilang, jangan digosok sabun/dibungkus tisu (simpan di susu)
  - 10.00 Estrogen dari Ibu, payudara bayi bengkak bukan penyakit/bukan salah makan bunda, jangan dipencet
  - 11.00 **EKSPERIMEN** Otot Dasar Panggul, bayi mengeden sebelum BAB bukan karena bundanya salah makan, jangan colok termometer/batang sabun (**P.S. RPP varian H2: "Bunda yang cuti melahirkan tapi sudah memikirkan modul ajar"**)
  - 12.00 Rambut Bayi, kepala belakang botak bukan karena bundanya kurang kalsium, jangan kemiri bakar/tidur tengkurap (**jembatan IG**)
  - 13.00 Gerakan Ritmis Tidur, balita mengayun/membentur kepala sebelum tidur bukan karena bundanya kurang memeluk, jangan dibentak (**jembatan IG**)
  - 14.00 Virus Moluskum, bintil mutiara bukan tanda jorok, jangan dipencet/dikerik
  - 15.00 Selaput Sendi Pinggul, pincang setelah pilek bukan manja, jangan tukang urut (sinovitis transien)
  - 16.00 Asam Lambung, guru perih jam satu siang bukan lemah, jangan diganti kopi sachet (thread 11 bagian, Selasa tanpa promosi, pertanyaan "jam berapa baru sempat makan siang? drop di komen ya 😊")

### 7 Des 2026 (Senin)
- Followers Threads 76.355 (+8 dalam 7 hari dari 76.347 pada 29 Nov; +26 dari 5 Des, +55 dari titik terendah 76.300 pada 4 Des). Naik dua hari berturut-turut, bersamaan dengan 4 outlier bayi/tidur.
- 7 hari (29 Nov–6 Des, 30 Nov dan 1 Des kosong): 60 postingan tugas, rata-rata 5.881 views (median 1.774); tanpa outlier >20x (peyang, rewel tidur siang): 3.593. Views akun Tebar 1,02 jt (5 Des saja 326 rb). Klik akun 7 hari: 3.
- Top 3 (7 hari, x usual): kepala peyang 74.535 (37x, 179 share); rewel bangun tidur siang 69.934 (34,7x, 277 share); lidah putih bayi 32.209 (16x).
- Kemarin (6 Des, ±13–22 jam): rata-rata 10 postingan 6.245 (median 1.720); tidak ada >20x; tanpa 2 thread >5x: 1.512. Top 3: lidah putih bayi/Candida 32.209 (16x, 20 komentar organik, 61 share) di 08.00; bayi kuning/bilirubin 18.142 (9x, 14 komentar organik, 43 share) di 10.00; refleks Moro 2.191 (1,1x) di 14.00. Bottom 3: benjol kepala 904 (0,4x, P.S. F1) di 09.00; mimpi buruk 1.109 (0,6x, jembatan IG) di 13.00; katup vena 16.00 1.192 (0,6x, topic tag). Kejang demam (12.00, jembatan IG) 1.635 (0,8x).
- Soft selling vs biasa: thread soft selling terakhir (pita suara, 4 Des) 1.570 (0,8x); thread 16.00 kemarin 1.192; median thread 7 hari ±1.770. P.S. F1/F2: 904 dan 1.804.
- Otomatisasi komentar RPP: total 7 terpicu, 7 terkirim, 0 klik; tidak ada yang baru sejak 26 Nov (11 hari). Sudah 14 thread ber-P.S. dan 1 thread soft selling tanpa satu komentar RPP.
- Hari tanpa postingan (7 hari): 30 Nov dan 1 Des.
- Hasil eksperimen kemarin (topic tag "Guru" di 16.00): kalah (1.192 views, 0 komentar organik); tag tidak dipakai lagi.
- Eksperimen hari ini: P.S. RPP di thread berumus kuat (11.00 bayi tumbuh gigi) vs thread sekolah biasa (09.00 presentasi).
- Pelajaran: label yang membebaskan ibu dari rasa bersalah ("bukan karena bundanya...") pada topik bayi + larangan cara rumahan dari keluarga = 3 outlier dalam 2 hari (37x, 16x, 9x); topik tidur saja tidak cukup (mimpi buruk 0,6x). Outlier kini muncul di 08.00 dan 10.00 juga, jadi slot jam tetap kalah penting dari hook. Hari ini 4 thread bayi dengan label "bukan salah bunda/bukan manja" (08, 11, 12, 13) dan 4 thread berunsur malam/tidur (10, 11, 12, 13). PENGUMUMAN hanya 1 (07.00).
- Postingan terjadwal (Tebar):
  - 07.00 Taksifilin, rebung segar jangan direbus sebentar dengan panci tertutup, air rebusan pertama dibuang (PENGUMUMAN)
  - 08.00 Sfingter Esofagus Bawah, bayi gumoh bukan karena bundanya salah menyusui, jangan tengkurap/air putih
  - 09.00 Adrenalin, tangan gemetar saat presentasi bukan penakut, jangan ditertawakan (**P.S. RPP varian G2, pembanding: LKPD "ukur denyut nadi sebelum dan sesudah presentasi" + soal HOTS, sistem koordinasi**)
  - 10.00 Sawar Kulit, gatal lipatan siku tengah malam (eksim) bukan jorok, jangan air panas/balsem
  - 11.00 **EKSPERIMEN** Gigi Seri Susu, bayi rewel tumbuh gigi bukan manja, jangan kalung tumbuh gigi (**P.S. RPP varian G1: untuk guru yang ikut begadang menemani si kecil, generator RPP/LKPD/soal HOTS**)
  - 12.00 Saluran Hidung Bayi, napas "grok-grok" bukan karena bundanya membiarkan masuk angin, jangan balsem (**jembatan IG**)
  - 13.00 Nukleus Suprakiasmatik, bayi "kalong" bukan karena bundanya salah membiasakan, jangan obat tidur (**jembatan IG**)
  - 14.00 Insulin, leher gelap seperti beludru (akantosis nigrikans) bukan daki, jangan batu apung/jeruk nipis/pemutih
  - 15.00 Melitin, tersengat lebah saat Pramuka bukan ceroboh, jangan odol/dipencet
  - 16.00 Otot Penegak Tulang Belakang, punggung guru nyeri setelah koreksi bukan karena tua, jangan diinjak-injak (thread 11 bagian, tanpa topic tag; **soft selling Senin di akhir bagian 10: "P.S. guru to guru: malam koreksi ... komentar RPP"**)

### 6 Des 2026 (Minggu)
- Followers Threads 76.327 (−27 dalam 7 hari dari 76.354 pada 28 Nov; +27 dari 4 Des, hari pertama naik sejak 28 Nov).
- 7 hari (29 Nov–5 Des): 50 postingan tugas, rata-rata 5.199 views (median 1.776); tanpa outlier >20x: 3.027. Views akun Tebar 917 rb (−6%). Klik akun 7 hari: 2.
- Top 3 (7 hari, x usual): kepala peyang 63.388 (34,4x); rewel bangun tidur siang 51.258 (27,8x); menendang selimut 25.272 (13,7x). Bibir pecah 33.340 (13,6x) di urutan ke-4.
- Kemarin (5 Des, ±13–22 jam): rata-rata 10 postingan 12.632 (median 1.418); tanpa 2 outlier: 1.459. Top 3: kepala peyang 63.388 (34,4x, 67 komentar organik, 158 share) di 11.00; rewel bangun tidur siang 51.258 (27,8x, 198 share, jembatan IG) di 13.00; pitiriasis alba 2.721 (1,5x, jembatan IG) di 12.00. Bottom 3: mentimun pahit (PENGUMUMAN) 1.114 (0,6x); nyeri haid 1.117 (0,6x); skoliosis 1.136 (0,6x, P.S. E2). Bottom 7 hari: guru to guru tunggal 3 Des 153 (0,1x), 2 Des 263 (0,2x); salah bantal 992 (0,4x).
- Soft selling vs biasa: thread soft selling 16.00 (pita suara, 4 Des) 1.563 (0,8x); soft selling tunggal 2 Des 263; thread non-outlier 7 hari ±3.000. P.S. E1/E2: 1.244 dan 1.136 (di bawah median).
- Otomatisasi komentar RPP: total 7 terpicu, 7 terkirim, 0 klik; tidak ada yang baru sejak 26 Nov (10 hari).
- Hari tanpa postingan (7 hari): 30 Nov dan 1 Des.
- Hasil eksperimen kemarin (thread 16.00 non-promosi): menang untuk views (1.366, replikasi 4 Des), kalah untuk komentar organik guru (0).
- Eksperimen hari ini: topic tag Threads "Guru" pada thread 16.00 (Katup Vena).
- Pelajaran: rumus tidur/bangun tidur + label "bukan manja/bandel/salah bunda" + larangan rumahan + dialog orang dewasa yang lelah menghasilkan 3 outlier dalam 2 hari. Hari ini 4 thread tidur (Tidur REM, Refleks Moro, napas bayi, plus kejang demam malam hari) dan 4 thread bayi. Evaluasi mingguan pertama ditulis (lihat bagian Evaluasi mingguan).
- Postingan terjadwal (Tebar):
  - 07.00 Fitohemaglutinin, kacang merah setengah matang tidak aman di api kecil (PENGUMUMAN)
  - 08.00 Candida albicans, lidah putih bayi bukan selalu sisa susu, jangan dikerok kain/kuku
  - 09.00 Pembuluh Darah Kulit Kepala, benjol terbentur di sekolah bukan ceroboh, jangan ditekan koin/diurut (**P.S. RPP varian F1: contoh LKPD "P3K sederhana saat teman terbentur" yang tinggal dicetak**)
  - 10.00 Bilirubin, bayi kuning bukan karena kunyit, jangan hanya dijemur
  - 11.00 Rektum, menahan BAB di toilet sekolah bukan manja (**P.S. RPP varian F2: soal HOTS sistem pencernaan dari kasus ini**)
  - 12.00 Neuron, kejang demam bukan kesurupan, jangan sendok/jari/kopi ke mulut (**jembatan IG**)
  - 13.00 Tidur REM, mimpi buruk bukan penakut, jangan ditakut-takuti (**jembatan IG**)
  - 14.00 Refleks Moro, bayi menghentak tangan bukan "kagetan", jangan gunting/bawang/tumpukan bantal
  - 15.00 Pusat Napas di Batang Otak, napas periodik bayi bukan selalu sesak, jangan diguncang
  - 16.00 **EKSPERIMEN** Katup Vena, kaki guru bengkak setelah berdiri bukan lemah, jangan urut keras (thread 11 bagian, Minggu tanpa promosi, pertanyaan "drop di komen ya 😊", **topic tag "Guru"**)

### 5 Des 2026 (Sabtu)
- Followers Threads 76.299 (−37 dalam 7 hari; −14 dari 3 Des). Turun pelan setiap hari sejak 28 Nov (76.354).
- 27 Nov–4 Des: 60 postingan tugas, rata-rata 5.310 views (median 1.843); tanpa outlier >20x (bau mulut): 2.613. Views akun 7 hari 925 rb (Tebar: −8% vs minggu sebelumnya). Views harian: 2 Des 27.949, 3 Des 26.446. Klik akun 7 hari: 3.
- Top 3 (7 hari, x usual): bau mulut pagi 164.431 (119,7x); bibir pecah 33.333 (13,7x); hipotalamus/menendang selimut 6.732 (4,1x).
- Kemarin (4 Des, ±13–22 jam): rata-rata 10 postingan 2.293 (median 1.943); 9 thread edukasi 2.377. Top 3: menendang selimut 6.732 (4,1x, 9 share, jembatan IG); kerak susu bayi 2.191 (1,3x); ikan buntal (PENGUMUMAN) 2.174 (1,3x). Bottom 3: kornea/kelilipan 1.213 (0,7x, 1 komentar organik); pita suara 16.00 1.531 (0,9x); mengupil 1.569 (1,0x, jembatan IG). Geraham permanen (P.S. D2) 1.992 (1,2x) dengan 6 komentar organik, terbanyak hari itu.
- Soft selling vs biasa: thread soft selling 16.00 (pita suara) 1.531 vs soft selling tunggal sebelumnya ±346 vs thread non-outlier ±2.600. P.S. D1/D2: 1.586 dan 1.992, setara median.
- Otomatisasi komentar RPP: total 7 terpicu, 7 terkirim, 0 klik; tidak ada yang baru sejak 26 Nov (9 hari).
- Hari tanpa postingan (7 hari): 30 Nov dan 1 Des.
- Hasil eksperimen kemarin (format thread 16.00 + soft selling): menang untuk views (4,4 kali lipat), komentar RPP tetap 0.
- Eksperimen hari ini: replikasi format thread 16.00 di hari non-promosi (kandung kemih guru, pertanyaan "drop di komen").
- Pelajaran: pola tidur + label "bukan bandel" + larangan rumahan kembali jadi pemenang hari datar (menendang selimut). Jangkauan slot 16.00 bisa diperbaiki dengan format thread; masalah RPP sekarang jelas di ajakan/audiens. Sudah 10 thread P.S. dengan 5 bunyi berbeda (29 Nov–5 Des) tanpa satu pun komentar RPP.
- Postingan terjadwal (Tebar):
  - 07.00 Kukurbitasin, mentimun pahit tidak aman hanya karena ujungnya digosok (PENGUMUMAN)
  - 08.00 Tulang Kering, kaki O bayi bukan salah bentuk, jangan dibedong kencang
  - 09.00 Betasianin, pipis merah setelah buah naga bukan darah (PENGUMUMAN) (**P.S. RPP varian E1: LKPD praktikum indikator alami kulit buah naga, ekspor Word**)
  - 10.00 Prostaglandin, nyeri haid bukan manja, jangan disuruh "tahan saja"
  - 11.00 Tulang Tengkorak Bayi, kepala peyang bukan salah bunda, jangan bantal kacang hijau/tengkurap
  - 12.00 Kulit Pipi, bercak putih (pitiriasis alba) bukan cacingan, jangan salep panu (**jembatan IG**)
  - 13.00 Tidur Gelombang Lambat, rewel bangun tidur siang bukan manja, jangan dibentak (**jembatan IG**)
  - 14.00 Tulang Belakang, skoliosis bukan karena tas/duduk, jangan tukang urut (**P.S. RPP varian E2: LKPD "cek postur punggungmu" + soal HOTS, sistem gerak**)
  - 15.00 Clostridium tetani, tertusuk paku bukan ceroboh, jangan minyak tanah
  - 16.00 **EKSPERIMEN** Kandung Kemih, guru menahan pipis bukan guru yang kuat (thread 11 bagian, Sabtu tanpa promosi, ditutup pertanyaan "drop di komen ya 😊")

### 4 Des 2026 (Jumat)
- Followers Threads 76.313 (−33 dalam 7 hari; −12 dari 3 Des). Turun pelan setiap hari sejak 28 Nov (76.354).
- 26 Nov–3 Des: 60 postingan tugas, rata-rata 8.036 views (median 1.706); tanpa outlier >20x (Masseter, bau mulut): 2.565. Views akun 7 hari 928 rb (+189% vs minggu sebelumnya menurut Tebar, didorong 2 outlier 26 dan 28 Nov). Views harian: 2 Des 27.948. Klik akun 7 hari: 7 (1 pada 2 Des).
- Top 3 (7 hari, x usual): Otot Masseter 169.029 (135,7x); bau mulut pagi 164.308 (119,6x); bibir pecah 33.324 (13,7x).
- Kemarin (3 Des, metrik ±15–22 jam): thread rata-rata 2.199 (median 1.970), tanpa outlier. Top 3: gusi berdarah "bukan panas dalam" 5.487 (2,4x, 2 komentar organik); luka knalpot 2.625 (1,1x, jembatan IG); gondongan blau 2.211 (1,0x). Bottom 3: cacar air boleh mandi 1.071 (0,5x, 2 komentar organik); kapsaisin/air es (PENGUMUMAN) 1.143 (0,5x, P.S. C2); alveolus/kipas 1.527 (0,7x, P.S. C1). 2 Des (±44 jam) rata-rata thread 1.777, madu bayi tetap teratas 3.255 (1,4x).
- Soft selling vs biasa: soft selling tunggal 7 hari (26 Nov 357 bukan soft, 27 Nov 425, 2 Des 256) rata-rata ±340 vs thread non-outlier ±2.500. Guru to guru Kamis (kelas jam terakhir) 135 views (0,1x), 0 balasan.
- Otomatisasi komentar RPP: total 7 terpicu, 7 terkirim, 0 klik; tidak ada yang baru sejak 26 Nov (8 hari).
- Hari tanpa postingan (7 hari): 30 Nov dan 1 Des.
- Hasil eksperimen kemarin (P.S. topikal + materi pelajaran, C1/C2): kalah; bersama 2 Des, 4 thread P.S. topikal = 0 komentar RPP.
- Eksperimen hari ini: format slot 16.00 diganti dari postingan tunggal menjadi thread 11 bagian bertema guru (pita suara) dengan ajakan soft selling di akhir bagian 10.
- Pelajaran: label mitos "panas dalam" kembali jadi pemenang hari tanpa outlier (gusi, sebelumnya bibir pecah dan sudut bibir). PENGUMUMAN tentang sensasi (pedas, floaters) tetap lemah. Ajakan RPP lewat P.S. sudah 6 hari dengan 3 bunyi berbeda tanpa hasil; perlu perubahan yang lebih besar (format/audiens), dan bila tetap 0 sampai evaluasi Minggu, usulkan cara lain ke Devi.
- Postingan terjadwal (Tebar):
  - 07.00 Batang Rambut, bulu dicukur tidak tambah lebat, kumis pertama jangan ditertawakan (PENGUMUMAN)
  - 08.00 Kelenjar Minyak Kulit Kepala Bayi, kerak susu bukan jorok, jangan dikerok kuku
  - 09.00 Epiglotis, tersedak masih batuk jangan dicolok jari/ditelan nasi (**P.S. RPP varian D1: LKPD "kenapa kita tersedak" + soal HOTS, sistem pernapasan**)
  - 10.00 Kornea, kelilipan bukan cengeng, jangan dikucek/dijilat/dicongkel
  - 11.00 Tetrodotoksin, ikan buntal tidak aman setelah dimasak (PENGUMUMAN)
  - 12.00 Lendir Hidung, mengupil bukan jorok, jangan cotton bud/dibentak depan tamu (**jembatan IG**)
  - 13.00 Hipotalamus, menendang selimut bukan bandel, jangan dibungkus selimut tebal (**jembatan IG**)
  - 14.00 Gigi Geraham Pertama Permanen, bukan gigi susu, jangan dibiarkan berlubang (**P.S. RPP varian D2: LKPD "hitung gigimu sendiri" + soal HOTS, sistem pencernaan**)
  - 15.00 Kutikula, menggigit kuku saat ulangan bukan jorok, jangan dioles cabai
  - 16.00 **EKSPERIMEN** Pita Suara, suara guru habis tiap Jumat bukan kurang semangat (thread 11 bagian; **soft selling Jumat di akhir bagian 10: "P.S. guru to guru ... komentar RPP"**)

### 3 Des 2026 (Kamis)
- Followers Threads 76.325 (−11 dalam 7 hari; −8 dari 2 Des). Turun pelan sejak 28 Nov (76.354).
- 25 Nov–2 Des: 60 postingan tugas, rata-rata 7.862 views (median 1.584); tanpa outlier >20x (Masseter, bau mulut): 2.389. Thread rata-rata 8.691 (median 1.659). Views akun 7 hari 921 rb (+149% vs minggu sebelumnya menurut Tebar). Klik akun 7 hari: 7 (terakhir 27 Nov). Views harian: 30 Nov 3.735, 1 Des 18.946 (hari tanpa postingan).
- Top 3 (7 hari, x usual): Otot Masseter/gertak gigi 168.986 (135,8x); bau mulut pagi 164.181 (119,6x); bibir pecah "bukan panas dalam" 33.311 (13,7x).
- Kemarin (2 Des, metrik baru ±14–22 jam, bandingkan hati-hati): thread rata-rata 1.750 views (median 1.631), semua 0,5–1,4x, belum ada yang meledak. Top 3: madu untuk bayi (PENGUMUMAN, 07.00) 3.231 (1,4x); impetigo "darah kotor" 1.943 (0,8x); lingkar hitam mata 1.895 (0,8x). Bottom 3: refleks muntah/mual sikat gigi 1.164 (0,5x); sudut bibir/keilitis 1.209 (0,5x, jembatan IG); aflatoksin 1.380 (0,6x, P.S. A). Komentar organik hampir 0 (hanya tumit pecah 2).
- Soft selling kemarin (LKPD itu-itu saja) 250 views (0,1x), 0 balasan. Slot 16.00 7 hari: 360, 356, 424, 187, 840, 250 (rata-rata 403) vs thread non-outlier ±2.400.
- Otomatisasi komentar RPP: total 7 terpicu, 7 terkirim, 0 klik (tidak ada yang baru sejak 26 Nov 20.32 WIB; 7 hari tanpa komentar RPP).
- Hari tanpa postingan (7 hari): 30 Nov dan 1 Des.
- Hasil eksperimen kemarin (P.S. terkait topik, varian A/B): belum jelas, cenderung kalah; 0 komentar RPP dalam ±20 jam, views tidak tertekan. Nilai ulang 4 Des.
- Eksperimen hari ini: replikasi P.S. terkait topik dengan menyebut materi pelajaran (C1 sistem pernapasan 09.00, C2 kelarutan 14.00). Bila total tetap 0, ganti variabel ke letak P.S. atau format slot 16.00.
- Pelajaran: hari pertama setelah 2 hari kosong (2 Des) datar di 0,5–1,4x; seperti 25 Nov, momentum tampaknya turun setelah hari kosong, dan pemenang awal justru PENGUMUMAN keselamatan bayi (madu). Pola label + larangan tetap dipakai hari ini (gusi "panas dalam", luka bakar odol, kulit ayam "jorok", gondongan blau), ditambah mitos rumahan baru (paru-paru basah karena kipas, cacar air tidak boleh mandi).
- Postingan terjadwal (Tebar):
  - 07.00 Badan Vitreus, floaters bukan cacing mata, jangan ditetesi air sirih (PENGUMUMAN)
  - 08.00 Laktase, mulas setelah susu bukan manja, jangan dipaksa sambil dimarahi
  - 09.00 Alveolus, tidur depan kipas bukan penyebab "paru-paru basah" (**P.S. RPP varian C1: materi sistem pernapasan, LKPD/soal HOTS**)
  - 10.00 Gingiva, gusi berdarah bukan panas dalam, jangan berhenti disikat
  - 11.00 Virus Varisela-zoster, cacar air boleh mandi, yang berbahaya kuku menggaruk
  - 12.00 Dermis, luka bakar knalpot bukan ceroboh, jangan odol/mentega/kecap (**jembatan IG**)
  - 13.00 Keratin, keratosis pilaris "kulit ayam" bukan jorok, jangan batu apung (**jembatan IG**)
  - 14.00 Kapsaisin, air es tidak memadamkan pedas (PENGUMUMAN) (**P.S. RPP varian C2: praktikum kelarutan, LKPD**)
  - 15.00 Virus Gondongan, tidak sembuh dengan blau, jangan tetap masuk sekolah
  - 16.00 Guru to guru (Kamis, tanpa promosi): trik menghidupkan kelas jam terakhir

### 2 Des 2026 (Rabu)
- **Catatan: run 30 Nov dan 1 Des tidak berjalan atau gagal sebelum menjadwalkan** (tidak ada commit dan tidak ada thread @ipadevpro di Threads pada 30 Nov dan 1 Des; satu-satunya postingan 30 Nov adalah postingan pribadi Devi 03.39 "rate card meta.ai", 503 views, di luar tugas ini). Views harian 30 Nov turun ke 3.735 (dari 67 rb pada 29 Nov).
- Followers Threads 76.333 (−10 dalam 7 hari; −19 dari 29 Nov).
- 24 Nov–1 Des: 60 postingan tugas, rata-rata 7.800 views (median 1.392); tanpa outlier >20x (Masseter, bau mulut): 2.328. Thread rata-rata 8.624 (median 1.606). Views akun 7 hari 910 rb (+155% vs minggu sebelumnya menurut Tebar). Klik akun 7 hari: 6 (semuanya 25–27 Nov).
- Top 3 (7 hari, x usual): Otot Masseter/gertak gigi 168.933 (135,9x); bau mulut pagi 164.017 (119,5x, 300 share); kulit bibir/bibir pecah "bukan panas dalam" 33.288 (13,7x, 3 komentar organik, 17 share).
- Hari terakhir yang berisi postingan (29 Nov): thread rata-rata 5.975 views (tanpa bibir pecah: 2.561, turun tipis dari 2.916 pada 28 Nov). Top 3: bibir pecah 33.288 (13,7x); kutu air 3.628 (1,9x, jembatan IG, 3 komentar organik); tungau debu/bersin pagi 3.614 (1,4x, P.S. RPP). Bottom 3: salah bantal 985 (0,4x); lidah geografis (PENGUMUMAN) 1.802 (0,7x); biduran 2.082 (0,8x).
- Soft selling 7 hari (25 Nov 358, 27 Nov 422) rata-rata 390 vs guru to guru pertanyaan (24, 26, 28, 29 Nov: 151, 355, 184, 834) rata-rata 381 vs thread non-outlier sekitar 2.300. Slot 16.00 tetap 0,1–0,3x.
- Otomatisasi komentar RPP: total 7 terpicu, 7 terkirim, 0 klik (tidak ada yang baru sejak 26 Nov 20.32 WIB; 6 hari tanpa komentar RPP).
- Hari tanpa postingan (7 hari): 30 Nov dan 1 Des.
- Hasil eksperimen kemarin (baseline 29 Nov): P.S. generik tidak menekan views (1,4x di kedua thread) tetapi 0 komentar RPP → lanjut ke varian P.S. terkait topik.
- Eksperimen hari ini: bunyi P.S. dikaitkan dengan topik (varian HOTS di 09.00, varian LKPD di 14.00). Lihat bagian Eksperimen.
- Pelajaran: outlier ketiga format 11 bagian (bibir pecah) lagi-lagi memakai label mitos rumahan ("panas dalam") + larangan yang melukai (dikelupas) + keluhan sehari-hari semua umur. Hari ini 4 thread pola pemenang memakai rumus yang sama (sudut bibir "panas dalam", tumit pecah "jorok", impetigo "darah kotor", gigi ngilu "pakai arang"). Dua hari kosong menjatuhkan views harian ke ±3 rb; jaga agar tugas tetap jalan.
- Postingan terjadwal (Tebar):
  - 07.00 Spora Clostridium botulinum, madu bukan obat batuk bayi <1 tahun (PENGUMUMAN)
  - 08.00 Refleks Muntah, mual saat sikat gigi pagi bukan manja, jangan dipaksa sambil dimarahi
  - 09.00 Aflatoksin, kacang berjamur tidak aman setelah digoreng (PENGUMUMAN) (**P.S. RPP varian A: contoh soal HOTS tentang topik ini**)
  - 10.00 Dentin, gigi ngilu minum es bukan selalu berlubang, jangan digosok arang/garam kasar
  - 11.00 Vena Bawah Mata, lingkar hitam bukan otomatis begadang main HP
  - 12.00 Sudut Bibir, keilitis angularis bukan panas dalam, jangan diolesi odol (**jembatan IG**)
  - 13.00 Kulit Tumit, tumit pecah bukan jorok, jangan dikerik silet (**jembatan IG**)
  - 14.00 Linamarin, singkong pahit bukan kurang bumbu, jangan ditutupi gula (PENGUMUMAN) (**P.S. RPP varian B: bikin LKPD dari topik ini**)
  - 15.00 Staphylococcus aureus, impetigo bukan darah kotor, jangan dikelupas kuku
  - 16.00 Soft selling guru to guru (Rabu): sudut "LKPD yang itu-itu saja", ajakan komentar RPP

### 29 Nov 2026 (Minggu)
- Followers Threads 76.352 (−10 dalam 7 hari; +16 dari 28 Nov).
- 21–28 Nov: 60 postingan, rata-rata 7.505 views (median 1.254). Views akun 7 hari 975 rb (+110% vs minggu sebelumnya menurut Tebar). Klik akun 7 hari: 6.
- Top 3 (7 hari, x usual): Otot Masseter/gertak gigi 168.722 (136,6x); Bakteri Anaerob Lidah/bau mulut pagi 142.944 (106,8x, <1 hari, 26 komentar organik, 72 repost, 263 share); serumen 47.141 (58x).
- Kemarin (28 Nov), thread rata-rata 18.475 views (tanpa outlier bau mulut: 2.916, naik dari 1.553 pada 27 Nov). Top 3: bau mulut pagi 142.944 (106,8x); folikel rambut/rontok (PENGUMUMAN) 4.696 (3,5x); serat otot/DOMS class meeting 4.141 (3,1x, P.S. RPP) dan kram betis 4.087 (3,1x). Bottom 3: kudis santri 1.164 (0,9x, jembatan IG); panu 1.602 (1,2x, jembatan IG); beta-karoten telapak kuning 1.857 (1,4x).
- Soft selling 7 hari (25 Nov 352, 27 Nov 417) rata-rata 385 vs guru to guru pertanyaan (21, 24, 26, 28 Nov: 426, 150, 354, 161) rata-rata 273 vs thread 7 hari sekitar 8.000. Thread ber-P.S. RPP kemarin (DOMS 4.141, belekan 2.963) di atas rata-rata non-outlier.
- Otomatisasi komentar RPP: total 7 terpicu, 7 terkirim, 0 klik (tidak ada yang baru sejak 26 Nov 20.32 WIB).
- Hari tanpa postingan (7 hari): 22 dan 23 Nov.
- Pelajaran: outlier kedua format 11 bagian datang dari pola yang sama dengan Masseter: kebiasaan saat/sesudah tidur + label "jorok" + larangan cara rumahan yang melukai (kerik lidah pakai sendok) + adegan keluarga di meja makan. Slot 12.00/13.00 kemarin justru paling bawah: topik kulit menular (kudis, panu) kurang menyebar dibanding topik "semua orang mengalami". Hari ini 4 thread pola pemenang memakai keluhan umum sehari-hari (kutu air, biang keringat, telinga sakit setelah renang, bibir pecah) dengan larangan cara rumahan.
- Postingan terjadwal (Tebar):
  - 07.00 Isoaliin, bawang putih hijau di acar bukan racun (PENGUMUMAN)
  - 08.00 Papila Filiformis, lidah geografis bukan kotor/jamur, jangan digosok garam (PENGUMUMAN)
  - 09.00 Tungau Debu Rumah, bersin beruntun tiap pagi bukan masuk angin, jangan balsem (**P.S. RPP**)
  - 10.00 Sel Mast, biduran bukan kemasukan angin, jangan dikerok
  - 11.00 Otot Sternokleidomastoideus, salah bantal/tortikolis, jangan dikretek
  - 12.00 Trichophyton, kutu air bukan jorok, jangan pasta gigi (**jembatan IG**)
  - 13.00 Kelenjar Keringat Ekrin, biang keringat setelah upacara bukan jorok, jangan bedak tebal (**jembatan IG**)
  - 14.00 Kulit Liang Telinga, otitis eksterna setelah renang bukan cengeng, jangan minyak/korek (**P.S. RPP**)
  - 15.00 Kulit Bibir, bibir pecah karena dijilat bukan panas dalam, jangan dikelupas
  - 16.00 Guru to guru (Minggu, tanpa promosi): ritual kecil sebelum Senin

### 28 Nov 2026 (Sabtu)
- Followers Threads 76.336 (−28 dalam 7 hari; −10 dari 26 Nov).
- 20–27 Nov: 60 postingan, rata-rata 5.236 views (median 1.061); thread rata-rata 5.782 (median 1.137); guru to guru 323. Views akun 7 hari 656 rb (+72% vs minggu sebelumnya menurut Tebar, didorong Otot Masseter). Klik akun 7 hari: 9.
- Top 3 (7 hari, x usual): Otot Masseter/gertak gigi 168.269 (221x, 98 komentar organik, 71 repost); serumen 47.123 (58x); remaja lapar terus 26.094 (37,8x). Benjolan leher naik ke 7.131 (9,4x).
- Kemarin (27 Nov), thread rata-rata 1.553 views (naik dari 1.019 pada 25 Nov). Top 3: kutu rambut "bukan jorok, jangan minyak tanah" 2.584 (3,4x, 9 komentar organik); kutil "bukan karena kodok" 2.434 (3,2x, 3 komentar); otot siliaris/mata pegal HP 1.632 (2,1x). Bottom 3: brain freeze (PENGUMUMAN) 825 (1,1x); ulat gigi 1.040 (1,4x); muntah di bus 1.240 (1,6x). Semua thread kemarin ≥1,1x, tidak ada yang di bawah usual.
- Soft selling 7 hari (20, 25, 27 Nov): rata-rata 338 views, 0 komentar RPP baru; guru to guru pertanyaan (21, 24, 26 Nov) rata-rata 308; thread 5.782.
- Otomatisasi komentar RPP: total 7 terpicu, 7 terkirim, 0 klik (tidak ada yang baru sejak 26 Nov 20.32 WIB).
- Hari tanpa postingan (7 hari): 22 dan 23 Nov.
- Pelajaran: label "jorok" + larangan cara rumahan yang berbahaya (minyak tanah) + mitos penyebab ("karena kodok") konsisten paling tinggi di hari tanpa outlier; hook PENGUMUMAN tentang sensasi sesaat (brain freeze) paling rendah. P.S. RPP di bagian 10 belum menghasilkan satu pun komentar RPP dalam 4 hari; ajakan mungkin terlalu jauh di bawah. Hari ini 4 thread pola pemenang: kudis santri, panu, belekan (ASI), cantengan (silet).
- Postingan terjadwal (Tebar):
  - 07.00 Folikel Rambut, rontok saat disisir bukan karena keramas (PENGUMUMAN)
  - 08.00 Beta-karoten, telapak kuning karena pepaya/wortel vs sakit kuning (PENGUMUMAN)
  - 09.00 Bakteri Anaerob Lidah, bau mulut pagi bukan jorok, jangan dikerik sendok
  - 10.00 Serat Otot, pegal setelah class meeting bukan asam laktat (DOMS) (**P.S. RPP**)
  - 11.00 Otot Betis, kram malam bukan kurang darah, jangan ditusuk peniti
  - 12.00 Tungau Sarcoptes, kudis santri bukan jorok/tanda betah, jangan minyak tanah (**jembatan IG**)
  - 13.00 Malassezia, panu bukan jorok, jangan lengkuas/minyak tanah (**jembatan IG**)
  - 14.00 Adenovirus, belekan tidak menular lewat tatapan, jangan tetes ASI (**P.S. RPP**)
  - 15.00 Kuku Jempol Kaki, cantengan bukan jorok, jangan dicungkil silet
  - 16.00 Guru to guru (Sabtu, tanpa promosi): pertanyaan murid paling tak terduga

### 27 Nov 2026 (Jumat)
- Followers Threads 76.345 (−22 dalam 7 hari; +8 dari kemarin).
- 19–26 Nov: 60 postingan, rata-rata 4.510 views (median 913); thread rata-rata 4.981 (median 1.000); guru to guru rata-rata 276. Views akun 7 hari 656 rb (−48% vs minggu sebelumnya menurut Tebar).
- Top 3 (7 hari, x usual): Otot Masseter/gertak gigi 130.394 (110,5x, 54 komentar organik, metrik masih berjalan); serumen 47.108 (58,1x); remaja lapar terus 26.086 (37,8x).
- Bottom 3 thread (7 hari): gigi hiu 462 (0,4x); merinding Indonesia Raya 365 (0,5x); kerupuk melempem 369 (0,5x).
- Soft selling (20 Nov 265, 25 Nov 328) rata-rata sekitar 297 vs guru to guru pertanyaan sekitar 265 vs thread 4.981.
- Otomatisasi komentar RPP: total 7 terpicu, 7 terkirim, 0 klik (terakhir 26 Nov sekitar 20.32 WIB). Klik akun Threads 7 hari: 32.
- Hari tanpa postingan: 22 dan 23 Nov.
- Pelajaran: format 11 bagian tidak menghalangi viral; yang menentukan tetap hook. Tidur + mitos "cacingan" + reaksi orang tua di kamar malam hari = outlier terbesar sejauh ini. Hari ini 4 thread pola pemenang memakai label "jorok/lemah" + larangan cara rumahan berbahaya (minyak tanah, sundut obat nyamuk, pencet, duduk di atas koran).
- Postingan terjadwal (Tebar):
  - 07.00 Kasein, susu setelah jeruk bukan racun (PENGUMUMAN)
  - 08.00 HPV jenis kulit, kutil bukan karena kodok
  - 09.00 Streptococcus mutans, gigi berlubang bukan ulat gigi
  - 10.00 Memori Kerja, lupa setelah masuk kamar (doorway effect) (**P.S. RPP**)
  - 11.00 Saraf Trigeminal, brain freeze es serut (PENGUMUMAN)
  - 12.00 Kutu Rambut, bukan jorok, jangan minyak tanah (**jembatan IG**)
  - 13.00 Kelenjar Kelopak Mata, bintitan bukan karena mengintip (**jembatan IG**)
  - 14.00 Sistem Vestibular, muntah di bus study tour
  - 15.00 Otot Siliaris, mata pegal karena HP bukan radiasi (**P.S. RPP**)
  - 16.00 Soft selling guru to guru (Jumat): malam sebelum supervisi
- Catatan: mulai hari ini playbook pindah resmi ke repo ini (lihat header).

### 26 Nov 2026 (Kamis)
- Followers Threads 76.336 (−7 dari kemarin; −43 dalam 7 hari).
- 18–25 Nov: 60 postingan, rata-rata 2.260 views; thread biasa rata-rata 2.480, median 877. Views akun 7 hari 381 rb (−46% vs minggu sebelumnya).
- Top 3 (7 hari, x usual): serumen 47.082 (58,1x); remaja lapar terus 26.074 (37,8x); busa rebusan ayam 6.195 (8,4x). Top 3 kemarin (25 Nov): konka/hidung tersumbat bergantian 2.282 (2,7x, 3 komentar organik); Rhizopus/tempe 1.446 (1,7x); adenoid/mendengkur 1.248 (1,5x).
- Bottom 3 kemarin (non guru to guru): gigi hiu 451 (0,5x); wajah memerah dipanggil ke depan 526 (0,6x, berisi P.S. RPP); ngompol 563 (0,7x). Rata-rata thread 25 Nov 1.019 views, median 747.
- Soft selling 25 Nov (Hari Guru) 249 views, 2 balasan; rata-rata guru to guru/soft selling 7 hari 281 vs thread 2.480.
- Otomatisasi komentar RPP: total 5 terpicu, 5 terkirim, 0 klik (1 baru pada 25 Nov sekitar 17.32 WIB). Klik akun Threads 7 hari: 30, semuanya 18–20 Nov.
- Hari tanpa postingan dalam 7 hari: 22 dan 23 Nov; 24 Nov mulai pukul 09.00.
- Pelajaran: dua hari format 11 bagian belum ada yang di atas 3x. Hook "PENGUMUMAN:" tubuh/dapur sehari-hari lebih stabil daripada hook "BAPAK, IBU GURU:" soal emosi murid. Hari ini dicoba lebih banyak label "jorok/cacingan" + larangan cara rumahan (ngiler, kentut, gertak gigi) dan pubertas (sepatu sempit, uban).
- Postingan terjadwal (Tebar):
  - 07.00 Bromelain, lidah perih setelah makan nanas (PENGUMUMAN)
  - 08.00 Kelenjar Ludah, ngiler bukan cacingan
  - 09.00 Kompleks Motorik Migrasi, perut bunyi saat kelas hening (**P.S. RPP**)
  - 10.00 Melanosit, uban remaja jangan dicabuti
  - 11.00 Tuba Eustachius, telinga budeg di bus karyawisata (**P.S. RPP**)
  - 12.00 Lempeng Pertumbuhan Kaki, sepatu cepat sempit saat pubertas (**jembatan IG**)
  - 13.00 Bakteri Usus Besar, kentut di kelas (**jembatan IG**)
  - 14.00 Otot Masseter, gertak gigi saat tidur bukan cacingan
  - 15.00 Kelenjar Getah Bening, benjolan leher setelah pilek
  - 16.00 Guru to guru (Kamis, tanpa promosi): materi paling susah bikin murid "klik"
- Catatan: alat Projects tetap tidak tersedia; playbook asli di Project tidak bisa dibaca/diperbarui, yang diperbarui salinan repo ini.

### 25 Nov 2026 (Rabu, Hari Guru Nasional)
- Followers Threads 76.343 (−51 dalam 7 hari, sekitar −7/hari).
- Rata-rata views 17–24 Nov: 2.500 per postingan (50 postingan); thread biasa rata-rata 2.746, median 884.
- Top 3: serumen/kotoran telinga 47.039 (58,3x, 21 komentar organik); remaja lapar terus 26.055 (37,9x, 61 komentar organik); busa rebusan ayam 6.193 (8,4x).
- Bottom 3 (non guru to guru): kerupuk melempem 360; merinding Indonesia Raya 362; telapak tangan basah dan telinga berdenging sound system ±420.
- Soft selling (18 Nov soal HOTS 427, 20 Nov LKPD 258) rata-rata 343 vs thread biasa 2.746. Guru to guru tanpa promosi rata-rata 241.
- Otomatisasi komentar RPP: 4 terpicu, 4 terkirim, 0 klik (tidak ada yang baru sejak 19 Nov).
- Hari tanpa postingan: 17, 22, 23 Nov.
- Pelajaran: thread 24 Nov (pertama dengan 11 bagian) stabil 1,0–2,1x tetapi 0 komentar organik; pemenang tetap label negatif dibalik + larangan cara rumahan + pubertas/tidur/mitos makanan.
- Postingan terjadwal (Tebar):
  - 07.00 Konka, hidung tersumbat bergantian (siklus nasal)
  - 08.00 Rhizopus, bulu putih tempe
  - 09.00 Gigi Seri Dewasa, gigi hiu (persistensi gigi susu)
  - 10.00 Korteks Prefrontal, berjalan saat tidur
  - 11.00 Pembuluh Darah Pipi, murid wajah memerah (**P.S. RPP**)
  - 12.00 Neutrofil, bisul bukan karena telur (**jembatan IG**)
  - 13.00 Histamin, gatal setelah makan tongkol (**jembatan IG**)
  - 14.00 Vasopresin, mengompol bukan karena main api
  - 15.00 Adenoid, anak mendengkur keras (**P.S. RPP**)
  - 16.00 Soft selling guru to guru edisi Hari Guru (Rabu)
