# Skor pemain pertama : 7
# Skor pemain kedua   : 14
# Skor pemain ketiga  : 106

# Skor tertinggi adalah 106.

print('skor pemain pertama = ?')
pertama = int(input())
print('skor pemain kedua')
kedua = int(input())
print('skor pemain ketiga')
ketiga = int(input())

x = (pertama + kedua + abs(pertama - kedua)) / 2
tebesar = (ketiga + x + abs(ketiga - x)) / 2

print(f'skor pemain tertinggi = {tebesar}')



# maior(7, 14) = 7 + 14 + |7 - 14| / 2
# maior(7, 14) = 21 + |-7| / 2
# maior(7, 14) = 21 + 7 / 2
# maior(7, 14) = 28 / 2
# maior(7, 14) = 14



# maior(5, 1) = 5 + 1 + |5 - 1| / 2
# maior(5, 1) = 6 + |4| / 2
# maior(5, 1) = 6 + 4 / 2
# maior(5, 1) = 10 / 2
# maior(5, 1) = 5

# maior(5, 10) = 10