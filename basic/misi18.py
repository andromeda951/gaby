# Lama perjalanan (jam) : 10
# Kecepatan rata-rata   : 85

# Bahan bakar yang dibutuhkan = 70.833 liter

print('inputkan lama perjalanan')
waktu = int(input())
print('kecepatan rata')
kecepatan = int(input())

jarak = waktu*kecepatan
liter = jarak/12

print(f'bahan bakar yang dibutuhkan: {liter} liter')



# jarak     ~   konsumsi bbm
# 12 km butuh 1 liter
# 24 km butuh 2 liter
# 48 km butuh 4 liter