# Cryptography-Phase4
## Output:
```
== T1: ruang tebakan dan waktu serangan ==
      token_urlsafe(24), 32 karakter    192.0 bit  rata-rata 3.14e+51 detik
      5 karakter alfanumerik             29.8 bit  rata-rata 4.58e+02 detik
      md5(nomor urut) 100.000 file       16.6 bit  rata-rata 5.00e-02 detik
[LOLOS] T1a: token kuat tidak dapat ditelusuri (> 1e30 tahun)
[LOLOS] T1b: token pendek habis dalam kurang dari 1 jam
== T2: serangan menebak link ==
[LOLOS] T2a: md5(nomor urut) ditemukan setelah 48172 tebakan
[LOLOS] T2b: 200.000 tebakan acak vs 2.000 token kuat, kena = 0
[LOLOS] T2c: 2.000.000 tebakan vs 2.000 token pendek, kena = 4
== T3: lolos uji statistik belum tentu aman ==
[LOLOS] T3a: token kuat tampak acak
[LOLOS] T3b: md5(nomor urut) juga tampak acak, padahal dapat ditebak
== T4: sifat bearer pada link ==
[LOLOS] T4a: pemilik dapat membuka file
[LOLOS] T4b: orang lain yang menerima link ikut dapat membuka
[LOLOS] T4c: setelah dicabut, semua pemegang link ditolak
```
