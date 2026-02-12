print("1. Membuat array nilai mahasiswa")
nilai = [80, 90, 75, 88, 95]
print("Isi array nilai:", nilai)

print("\n2. Mengambil data dari array")
print("Nilai pertama :", nilai[0])
print("Nilai kedua   :", nilai[1])
print("Nilai kelima  :", nilai[4])

print("\n3. Mengubah data dalam array")
print("Nilai ke-3 sebelum diubah:", nilai[2])
nilai[2] = 100
print("Nilai ke-3 sesudah diubah:", nilai[2])
print("Isi array sekarang:", nilai)

print("\n4. Menambah data ke array")
nilai.append(70)
print("Isi array setelah ditambah:", nilai)

print("\n5. Menghapus data terakhir")
nilai.pop()
print("Isi array setelah dihapus:", nilai)

print("\nJumlah data dalam array:", len(nilai))