# Koordinat X : 0
# Koordinat Y : 0

# Robot berada di titik asal


# Jika x = 0 dan y = 0, robot berada di titik asal.
# Jika x = 0, robot berada di sumbu Y.
# Jika y = 0, robot berada di sumbu X.
# Selain itu, tentukan robot berada di Kuadran I, II, III, atau IV.


# > >= < <= == !=
x = int(input("masukkan koordinat x: "))
y = int(input("masukkan koordinat y: "))
if x == 0 and y != 0:
    print("robot berada di sumbu y")
elif x != 0 and y == 0:
    print("robot berada di sumbu x")
elif x > 0 and y > 0:
    print("tentukan robot di quadrat I")
elif x < 0 and y > 0:
    print("tentukan robot di quadrat II")
elif x < 0 and y < 0:
    print("tentukan robot di quadrat III")
elif x > 0 and y < 0:
    print("tentukan robot di quadrat IV")
elif y == 0 and x == 0:
    print("robot di titik asal")