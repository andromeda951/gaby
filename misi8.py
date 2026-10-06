# Jumlah barang kasir 1 : 10
# Harga barang (Rp)     : 6000

# Jumlah barang kasir 2 : 15
# Harga barang (Rp)     : 10000

# Selisih pendapatan = 26000

# kasir1 = 10*6000 = 60000
# kasir2 = 15*10000 = 150000

# selisih = kasir2 - kasir1 = 150000 - 60000 = 90000

print('jumlah barang kasir1 = ?')
jk=int(input())
print('harga barang kasir1 = ?')
hk=int(input())

print('jumlah barang kasir2 = ?')
jk2 = int(input())
print('harga barang kasir2 = ?')
hk2 = int(input())

kasir1 = jk*hk
kasir2 = jk2*hk2 
selisih = kasir2 - kasir1

print(f'selisih pendapatan = {selisih}')

