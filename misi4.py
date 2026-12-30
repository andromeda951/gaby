# ===== Food Court CodeVille =====

# Kode menu : 1
# Jumlah    : 3

# Total pembayaran : Rp75.000


# Food Court CodeVille memiliki beberapa menu favorit.

# Kode	Menu	        Harga
# 1	    Burger	        Rp25.000
# 2	    Hot Dog	        Rp18.000
# 3	    Kentang Goreng	Rp12.000
# 4	    Es Teh	        Rp8.000
# 5	    Jus Jeruk	    Rp15.000

print("Kode menu =")
kode = float(input())
print("Masukkan jumlah =")
jumlah = float(input())
if kode == 1:
    harga = 25000
elif kode == 2:
    harga = 18000
elif kode == 3:
    harga = 12000
elif kode == 4:
    harga = 8000
elif kode == 5:
    harga = 15000
    
print(f"total pembayaran : {harga * jumlah}")





