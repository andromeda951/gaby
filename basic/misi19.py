# Jumlah uang yang akan ditarik : 576000

# Pecahan yang dikeluarkan
# Rp100.000 : 5 lembar
# Rp50.000  : 1 lembar
# Rp20.000  : 1 lembar
# Rp10.000  : 0 lembar
# Rp5.000   : 1 lembar
# Rp2.000   : 0 lembar
# Rp1.000   : 1 lembar
print('jumlah uang yang akan ditarik')
uang = int(input())

uang100 = uang // 100000
sisa100 = uang % 100000

uang50 = sisa100 // 50000
sisa50 = sisa100 % 50000

uang20 = sisa50 // 20000
sisa20 = sisa50 % 20000

uang10 = sisa20 // 10000
sisa10 = sisa20 % 10000

uang5 = sisa10 // 5000
sisa5 = sisa10 % 5000

uang2 = sisa5 // 2000
sisa2 = sisa5 % 2000

uang1 = sisa2 // 1000

print(f'Rp100.000 : {uang100} lembar') 
print(f'Rp50.000 : {uang50} lembar') # Rp100.000 : 5 lembar
print(f'Rp20.000 : {uang20} lembar')
print(f'Rp10.000 : {uang10} lembar')
print(f'Rp5.000 : {uang5} lembar')
print(f'Rp2.000 : {uang2} lembar')
print(f'Rp1.000 : {uang1} lembar')



# uang = 576000 = 5*100000 + 1*50000 + 1*20000 + 1*5000 + 1*1000

# 576000 // 100000 = 5 lembar100
# sisa = 576000 % 100000 = 76000

# 76000 // 50000 = 1 lembar50
# sisa = 76000 % 50000 = 26000

# 26000 // 20000 = 1 lembar20
# sisa = 26000 % 20000 = 6000

# 6000 // 10000 = 0 lembar10
# sisa = 6000 % 10000 = 6000

# 6000 // 5000 = 1 lembar5
# sisa = 6000 % 5000 = 1000

# 1000 // 2000 = 0 lembar2
# sisa = 1000 % 2000 = 1000

# 1000 // 1000 = 1 lembar1












# 1 / 3 = 0 sisa 1
# 2 / 3 = 0 sisa 2
# 3 / 3 = 1 sisa 0
# 4 / 3 = 1 sisa 1
# 5 / 3 = 1 sisa 2  
# 6 / 3 = 2 sisa 0
# 7 / 3 = 2 sisa 1
# 8 / 3 = 2 sisa 2

# 1 % 3 = 1
# 2 % 3 = 2
# 3 % 3 = 0
# 4 % 3 = 1
# 5 % 3 = 2  
# 6 % 3 = 0
# 7 % 3 = 1
# 8 % 3 = 2

