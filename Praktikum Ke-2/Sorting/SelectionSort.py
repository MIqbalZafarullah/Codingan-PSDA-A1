def selection_sort(data):
    n = len(data)

    for i in range(n):
        indeks_terkecil = i

        for j in range(i + 1, n):
            if data[j] < data[indeks_terkecil]:
                indeks_terkecil = j

        # tukar data
        data[i], data[indeks_terkecil] = data[indeks_terkecil], data[i]

    return data

angka = [5, 3, 8, 4, 2]
print("Sebelum sorting:", angka)
print("Sesudah sorting:", selection_sort(angka))
