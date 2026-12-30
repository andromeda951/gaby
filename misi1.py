# Masukkan A : 2
# Masukkan B : 3
# Masukkan C : 2
# Masukkan D : 6

# Data diterima.

# Data diterima jika:
#   Nilai B lebih besar dari C.
#   Nilai D lebih besar dari A.
#   Jumlah C + D lebih besar daripada A + B.
#   Nilai C dan D harus lebih besar dari 0.
#   Nilai A harus merupakan bilangan genap.

A = int(input())
B = int(input())
C = int(input())
D = int(input())

# and or not

if B > C and (C+D)>(A+B) and C > 0 and D > 0 and A % 2 == 0 and D > A:
    print("Data diterima")
else:
    print("Data tidak diterima")




# if B > C:
#     if (C+D)>(A+B):
#         if C > 0 and D > 0:
#             if A % 2 == 0:
#                 if D > A:
#                     print("Data diterima")
#                 else:
#                     print("data tidak diterima")
#             else:
#                 print("data tidak diterima")
#         else:
#             print("data tidak diterima")
#     else:
#         print("data tidak diterima")
# else:
#     print("Data tidak diterima")



# and or not
# > >= < <= == !=

# if condition1:
#     perintah1
#     perintah2
# elif condition2:
#     perintah3
#     perintah4
# elif condition3:
#     perintah5
#     perintah6
# else:
#     perintah7
#     perintah8