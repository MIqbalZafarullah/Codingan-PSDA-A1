data = [10, 25, 7, 30, 31, 18]
cari = 18

ditemukan = False

for i in range(len(data)):
    if data[i] == cari:
        print("Data ditemukan di indeks", i)
        ditemukan = True
        break

if not ditemukan:
    print("Data tidak ditemukan")