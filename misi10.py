# TODO: PR, perbaiki bug di bawah

# Masukkan sisi pertama : 6
# Masukkan sisi kedua   : 6
# Masukkan sisi ketiga  : 6

# Hasil
# Segitiga Lancip
# Segitiga Sama Sisi	



A = int(input("inputkan A: "))
B = int(input("inputkan B: "))
C = int(input("inputkan C: "))
if B > A and B > C:
  X = A
  A = B
  B = X
elif C > A and C > B:
  X = A
  A = C
  C = X
    
if A >= B + C:
  print("TIDAK MEMBENTUK SEGITIGA")
elif A**2 == B**2 + C**2:
  print("SEGITIGA SIKU-SIKU")
elif A**2 > B**2 + C**2:
  print("SEGITIGA TUMPUL")
elif 5**2 < B**2 + C**2:
  print("SEGITIGA LANCIP")

if A == C or A == B or B == C:
  print("SEGITIGA SAMA KAKI")
elif A == B == C:
  print("SEGITIGA SAMA SISI")
  
# Asumsi kalau A paling besar
# Jika A >= B + C, TIDAK MEMBENTUK SEGITIGA
# Jika A^2 = B^2 + C^2, SEGITIGA SIKU-SIKU
# Jika A^2 > B^2 + C^2, SEGITIGA TUMPUL
# Jika A^2 < B^2 + C^2,SEGITIGA LANCIP
# Jika ketiga sisi memiliki panjang yang sama, SEGITIGA SAMA SISI
# Jika hanya dua sisi yang sama panjang dan sisi ketiganya berbeda, SEGITIGA SAMA KAKI
