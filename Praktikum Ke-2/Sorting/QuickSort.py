def quick_sort(data):
    if len(data) <= 1:
        return data

    pivot = data[0]
    kiri = []
    kanan = []

    for i in range(1, len(data)):
        if data[i] < pivot:
            kiri.append(data[i])
        else:
            kanan.append(data[i])

    return quick_sort(kiri) + [pivot] + quick_sort(kanan)

angka = [5, 3, 8, 4, 2]
print("Sebelum sorting:", angka)
print("Sesudah sorting:", quick_sort(angka))
