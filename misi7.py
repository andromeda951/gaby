# Masukkan angka pertama : 3
# Masukkan angka kedua   : 1
# Masukkan angka ketiga  : 2

# Urutan dari kecil ke besar
# 1
# 2
# 3

# Urutan semula
# 3
# 1
# 2


a = int(input("Masukkan angka pertama: "))
b = int(input("Masukkan angka kedua: "))
c = int(input("Masukkan angka ketiga: "))
print("urutan dari kecil ke besar:")
if a >= b and a >= c and b >= c:
    print(c)
    print(b)
    print(a)
if b >= a and b >= c and a >= c:
    print(c)
    print(a)
    print(b)
if a > b and a > c and c > b:
    print(b)
    print(c)
    print(a)
if b > a and b > c and c > a:
    print(a)
    print(c)
    print(b)
if c >= a and c >= b and b >= a:
    print(a)
    print(b)
    print(c)
if c > a and c > b and a > b:
    print(b)
    print(a)
    print(c)


print("urutan semula")
print(a)
print(b)
print(c)












# a = int(input("Masukkan angka pertama: "))
# b = int(input("Masukkan angka kedua: "))
# c = int(input("Masukkan angka ketiga: "))
# print("urutan dari kecil ke besar:")
# if a >= b and a >= c:
#     if c < b:    
#         print(c)
#         print(b)
#         print(a)
#     else:
#         print(b)
#         print(c)
#         print(a)  
# elif b >= a and b >= c:
#     if a < c:
#         print(a)
#         print(c)
#         print(b)
#     else:
#         print(c)
#         print(a)
#         print(b)
# else:
#     if a < b:
#         print(a)
#         print(b)
#         print(c)
#     else:
#         print(b)
#         print(a)
#         print(c)
        

# print("urutan semula")
# print(a)
# print(b)
# print(c)
