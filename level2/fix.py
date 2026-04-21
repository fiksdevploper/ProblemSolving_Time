def hitung_rata(nilai):
    total = 0
    for n in nilai:
        total += n
    return total / len(nilai)

angka = [80, 90, 75, 85]
angka.append(100) #catatan: tidak boleh ada [100] untuk dimasukan data ke list

print(f"Rata-rata: {hitung_rata(angka)}")