kursi = [
    ["A1", "A2", "A3"],
    ["B1", "B2", "B3"],
    ["C1", "C2", "C3"]
]

print("\nDenah kursi awal:")
print(kursi)

print("\nAmbil beberapa kursi:")
print("Kursi A2:", kursi[0][1])
print("Kursi B3:", kursi[1][2])
print("Kursi C1:", kursi[2][0])

print("\nMenandai kursi B2 sebagai TERISI (X)")
kursi[1][1] = "X"

print("Denah kursi sekarang:")
print(kursi)

print("\n=== SELESAI ===")