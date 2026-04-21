def hitung_nilai(mahasiswa):
    hasil = {}
    for nama, nilai in mahasiswa.items():
        rata = sum(nilai) / len(nilai)
        if rata >= 90:
            grade = "A"
        elif rata >= 80:
            grade = "B"
        elif rata >= 70:
            grade = "C"
        else:
            grade = "D"
        hasil[nama] = {"rata": rata, "grade": grade}
    return hasil

data = {
    "Fikri": [85, 90, 92],
    "Budi": [70, 65, 80],
    "Sari": [95, 98, 100],
}

for nama, info in hitung_nilai(data).items():
    print(f"{nama}: rata-rata {info['rata']:.1f}, grade {info['grade']}")

total_mahasiswa = 0
for nama in data:
    total_mahasiswa += 1

print(f"Total mahasiswa: {total_mahasiswa}")