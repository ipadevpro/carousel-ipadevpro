from kompos import *
JANGAN = ('JANGAN BURU-BURU', 'BERI SUPLEMEN!')
# n: (judul baris 1, judul baris 2, warna, isi dialog); *kata* = disorot kuning
S = {1: ('KEPALA BAYI', 'BASAH KERINGAT?', YEL, None),
     2: ('TUBUHNYA SEDANG', 'BUANG PANAS', CYAN, ['Kepala bayi *besar* dibanding', 'tubuhnya. *Saraf simpatis*', 'menyalakan keringat di sana', 'untuk *mendinginkan tubuh*.']),
     3: ('3 HAL YANG', 'DIHINDARI DULU', RED, ['*Suplemen* tanpa diperiksa.', '*Kipas* langsung ke kepala.', '*Selimut* berlapis-lapis.']),
     4: ('BIKIN KAMARNYA', 'LEBIH SEJUK', GRN, ['*1* Pakaikan baju tipis.', '*2* Kurangi selimut.', '*3* Beri aliran udara.', '*4* Usap pakai kain lembut.']),
     5: ('KE BIDAN ATAU', 'DOKTER KALAU..', PINK, ['Napas *cepat atau terengah*', 'saat menyusu, sering', '*tersedak*, *berat sulit naik*,', 'atau tampak *lemas*.']),
     6: ('BUNDA, IKUTLAH', 'BERISTIRAHAT', YEL, ['Ini *umumnya normal*, kok.', '*Kirim ke satu ibu*', '*yang lagi cemas.*'])}
def tempel(im, n, P):      # tanda X di atas benda
    if n == 1: silang(im, P['botol'], 14)
    if n == 3:
        for i in range(3): silang(im, P[f'b{i}'], 14)
