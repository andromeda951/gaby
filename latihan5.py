# Buatlah program menerima input usia seseorang dan 
# menampilkan kategori usia berdasarkan aturan berikut:
 
# Usia kurang dari 18 tahun: "Remaja"
# Usia antara (inklusif) 18 dan 25 tahun: "Dewasa Muda"
# Usia antara (inklusif) 26 dan 60 tahun: "Dewasa"
# Usia lebih dari 60 tahun: "Lanjut Usia

# Masukan umur anda : 
# 65
# Lanjut Usia

print("masukkan umur anda:")
#
umur = int(input())
if umur < 18:
    print("Remaja")
elif umur >= 18 and umur <= 25:
    print("Dewasa Muda")
elif umur >= 26 and umur <= 60:
    print("Dewasa")
elif umur > 60:
    print("Lanjut Usia")