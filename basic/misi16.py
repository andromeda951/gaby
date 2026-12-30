# Koordinat titik pertama
# x1 : 1.0
# y1 : 7.0

# Koordinat titik kedua
# x2 : 5.0
# y2 : 9.0

# Jarak kedua titik = 4.4721

import math

print('x1 = ?')
x1 = int(input())
print('y1 = ?')
y1 = int(input())
print('x2 = ?')
x2 = int(input())
print('y2 = ?')
y2 = int(input())

jarak = math.sqrt((x1 - x2)**2 + (y1 - y2)**2)
print(f'{jarak:.4f}')