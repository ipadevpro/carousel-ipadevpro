from kompos import *
JANGAN = ('JANGAN DITABURI', 'BEDAK!')
# n: (judul baris 1, judul baris 2, warna, isi dialog); *kata* = disorot kuning
S = {1: ('LEHER BAYI', 'MERAH & LECET?', YEL, None),
     2: ('BUKAN KARENA', 'JARANG MANDI', CYAN, ['Lipatannya *hangat, lembap,*', '*kurang udara*. Kuman dan', 'jamur alami kulit jadi', 'tumbuh berlebihan.']),
     3: ('3 BARANG YANG', 'DIHINDARI DULU', RED, ['*Bedak* jadi pasta di luka.', '*Telon* perih di kulit lecet.', '*Sabun antiseptik* bisa', 'memperparah iritasi.']),
     4: ('KUNCINYA', 'HARUS KERING', GRN, ['*1* Basuh air hangat.', '*2* Tepuk sampai kering.', '*3* Biarkan terbuka sebentar.', '*4* Seka sisa susu di dagu.']),
     5: ('KE BIDAN ATAU', 'DOKTER KALAU..', PINK, ['Ada *bintik merah* di sekitar,', '*lepuh, nanah*, atau *demam*.', 'Atau belum membaik', 'dalam *2-3 hari*.']),
     6: ('BUKAN SALAH', 'BUNDA!', YEL, ['Dia cuma lagi montok.', '*Kirim ke satu ibu baru*', '*yang kamu kenal.*'])}
def tempel(im, n, P):      # tanda X di atas benda
    if n == 1: silang(im, P['bedak'], 17)
    if n == 3:
        for i in range(3): silang(im, P[f'b{i}'])
