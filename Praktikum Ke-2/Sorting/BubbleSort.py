def bubble_sort(data):
    n = len(data)

    for i in range(n):
        for j in range(0, n - i - 1):
            if data[j] > data[j + 1]:
                # tukar posisi
                data[j], data[j + 1] = data[j + 1], data[j]

    return data

angka = [5, 3, 8, 4, 2]
print("Sebelum sorting:", angka)
print("Sesudah sorting:", bubble_sort(angka))
