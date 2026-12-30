# Masukkan durasi (detik) : 3725

# Hasil = 1:2:5

print('massukkan durasi:')
detik= int(input())

jam = detik // 3600
sisa = detik % 3600
menit = sisa // 60
sisa = sisa % 60
detik = sisa

print(f'Hasil = {jam}:{menit}:{detik}')
# Hasil = 1:2:5

# 3665 // 3600 = 1 jam
# 65 // 60 = 1 menit



# 1 jam = 60 menit = 3600 detik
# 60 menit = 3600 detik
# 1 menit = 60 detik