# Nilai Biologi    : 80
# Nilai Fisika     : 99
# Nilai Matematika : 85
# Nilai Sejarah    : 90

# Rata-rata : 90
# Status    : Ujian Perbaikan

# Nilai ujian perbaikan : 70

# Status akhir : Lulus
# Nilai akhir  : 64.37

# Jika nilai akhir baru minimal 5,0, siswa dinyatakan lulus.


# Nilai 70 atau lebih → Lulus
# Nilai kurang dari 50 → Tidak Lulus
# Nilai antara 50 hingga 69 → Ujian Perbaikan

biology = int(input("masukkan nilai biology: "))
fisika = int(input("masukkan nilai fisika: "))
matematika = int(input("masukkan nilai matematika: "))
sejarah = int(input("masukkan nilai sejarah: "))
Ratarata = (biology + fisika + matematika + sejarah) / 4
print(f"Rata Rata = {Ratarata}")
if Ratarata >= 70:
    print("Lulus")
elif Ratarata <= 50:
    print("tidak lulus")
else:
    print("Remed")
    remed = int(input("nilai remed: "))
    Nilai = (remed + Ratarata) / 2
    print(f"Nilai akhir = {Nilai}")
    if Nilai >= 50:
        print("Lulus")
    elif Nilai < 50:
        print("Tidak Lulus")
    