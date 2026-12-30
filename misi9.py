# Bilangan pertama : 6
# Bilangan kedua   : 25
# Kedua bilangan BUKAN kelipatan.

a = int(input("input kan bilangan pertama: ")) # 10
b = int(input("input kan bilangan kedua: ")) # 5
if b % a == 0 or a % b == 0:
	print("Kedua bilangan MERUPAKAN kelipatan.")
else:
  	print("Kedua bilanga BUKAN kelipatan.")

# 6 / 24 = 0 reminder 6
# 23 / 24 = 0 reminder 23
# 24 / 24 = 1 reminder 0
# 25 / 24 = 1 reminder 1
# 26 / 24 = 1 reminder 2