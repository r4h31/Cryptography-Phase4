import hashlib
import math
import random
import secrets
import string
from collections import Counter

ALFA = string.ascii_letters + string.digits


def token_kuat():
    return secrets.token_urlsafe(24)


def token_md5_urut(n):
    return hashlib.md5(str(n).encode()).hexdigest()


def token_pendek(rng):
    return "".join(rng.choice(ALFA) for _ in range(5))


def hasil(nama, lolos):
    print(f"[{'LOLOS' if lolos else 'GAGAL'}] {nama}")
    return lolos


print("== T1: ruang tebakan dan waktu serangan ==")
kandidat = {
    "token_urlsafe(24), 32 karakter": 24 * 8,
    "5 karakter alfanumerik": 5 * math.log2(62),
    "md5(nomor urut) 100.000 file": math.log2(100000),
}
laju = 1_000_000
for nama, bit in kandidat.items():
    detik = 2 ** (bit - 1) / laju
    print(f"      {nama:32s} {bit:6.1f} bit  rata-rata {detik:.2e} detik")
hasil("T1a: token kuat tidak dapat ditelusuri (> 1e30 tahun)",
      2 ** 191 / laju / 3.156e7 > 1e30)
hasil("T1b: token pendek habis dalam kurang dari 1 jam",
      2 ** (kandidat["5 karakter alfanumerik"] - 1) / laju < 3600)

print("== T2: serangan menebak link ==")
korban = token_md5_urut(48172)
tebakan = 0
for n in range(1, 100001):
    tebakan += 1
    if token_md5_urut(n) == korban:
        break
hasil(f"T2a: md5(nomor urut) ditemukan setelah {tebakan} tebakan",
      tebakan == 48172)
kuat = {token_kuat() for _ in range(2000)}
kena = sum(1 for _ in range(200000) if token_kuat() in kuat)
hasil(f"T2b: 200.000 tebakan acak vs 2.000 token kuat, kena = {kena}",
      kena == 0)
rng = random.Random(1)
pendek = {token_pendek(rng) for _ in range(2000)}
att = random.Random(2)
kena = sum(1 for _ in range(2_000_000) if token_pendek(att) in pendek)
hasil(f"T2c: 2.000.000 tebakan vs 2.000 token pendek, kena = {kena}",
      kena > 0)

print("== T3: lolos uji statistik belum tentu aman ==")


def sebaran_merata(daftar, alfabet):
    c = Counter("".join(daftar))
    total = sum(c.values())
    ideal = total / len(alfabet)
    return max(abs(c[a] - ideal) / ideal for a in alfabet) < 0.1


md5_list = [token_md5_urut(n) for n in range(1, 20001)]
kuat_list = [secrets.token_hex(16) for _ in range(20000)]
hex_ = "0123456789abcdef"
hasil("T3a: token kuat tampak acak", sebaran_merata(kuat_list, hex_))
hasil("T3b: md5(nomor urut) juga tampak acak, padahal dapat ditebak",
      sebaran_merata(md5_list, hex_))

print("== T4: sifat bearer pada link ==")
toko = {}
t = token_kuat()
toko[t] = "laporan.pdf"


def akses(token):
    return toko.get(token)


hasil("T4a: pemilik dapat membuka file", akses(t) == "laporan.pdf")
hasil("T4b: orang lain yang menerima link ikut dapat membuka",
      akses(t) == "laporan.pdf")
del toko[t]
hasil("T4c: setelah dicabut, semua pemegang link ditolak",
      akses(t) is None)
