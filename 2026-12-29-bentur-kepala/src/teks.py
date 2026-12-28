from kompos import *
JANGAN = ('JANGAN BENTAK', 'BALITAMU!')
# n: (judul baris 1, judul baris 2, warna, isi dialog); *kata* = disorot kuning
S = {1: ('BENTURKAN KEPALA', 'KE BANTAL?', YEL, None),
     2: ('OTAKNYA SEDANG', 'CARI IRAMA', CYAN, ['Balita yang mengayun atau', 'membenturkan kepala pelan', 'sedang *menenangkan diri*,', 'bukan *kurang dipeluk*.']),
     3: ('KALAU DIBENTAK,', 'MALAH TERJAGA', RED, ['Dibentak atau *dipegangi*', '*kencang* bikin ia menangis', 'dan butuh irama itu', '*lebih lama* lagi.']),
     4: ('TUGASMU: JAGA', 'AYUNANNYA AMAN', GRN, ['*1* Jauhkan sudut tajam.', '*2* Jauhkan dinding keras.', '*3* Ranjang tidak bergeser.', '*4* Rutin tidur teratur.']),
     5: ('KE DOKTER ANAK', 'KALAU..', PINK, ['Ada *luka*, sering di *siang*', '*hari*, masih kuat *setelah*', '*sekitar 5 tahun*, atau cemas', 'soal *perkembangannya*.']),
     6: ('BUKAN KURANG', 'KASIH SAYANG', YEL, ['Itu ayunan kecil buatannya.', '*Kirim ke satu orang tua*', '*yang punya balita.*'])}
def tempel(im, n, P):      # tanda X di atas benda
    if n == 1: silang(im, P['toa'], 12)
