data = [2, 7, 10, 18, 25, 30, 50]
cari = 18

kiri = 0
kanan = len(data) - 1
ditemukan = False

while kiri <= kanan:
    tengah = (kiri + kanan) // 2

    if data[tengah] == cari:
        print("Data ditemukan di indeks", tengah)
        ditemukan = True
        break
    elif data[tengah] < cari:
        kiri = tengah + 1
    else:
        kanan = tengah - 1

if not ditemukan:
    print("Data tidak ditemukan")