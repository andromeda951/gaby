# nilai >= 70 cetak "selamat anda lulus"
# nilai >=50 cetak "anda harus remedial" 
# jika tidak cetak "maaf anda belum lulus"

# masukan nilai :
# 78
# selamat anda lulus

print('masukkan nilai =')
x = int(input())
if x >= 70: 
    print('selamat anda lulus')
elif x >= 50:
    print('anda harus remedial')
else:
    print('maaf anda belum lulus')