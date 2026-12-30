# Masukkan suhu : 
# 25.00
# Suhu berada pada interval [0, 25]

# [0, 25]
# (25, 50]
# (50, 75]
# (75, 100]

print("Masukkan suhu =")
suhu = float(input())
if suhu >= 0 and suhu <= 25:
    print("[0, 25]")
elif suhu > 25  and suhu <= 50:
    print("(25, 50]")
elif suhu > 50 and suhu <= 75:
    print("(50, 75]")
elif suhu > 75 and suhu <= 100:
    print("(75, 100]")


# 25.7


# suhu >= 0
# suhu > 0
# suhu < 0
# suhu <= 0
# suhu == 0
# suhu != 0