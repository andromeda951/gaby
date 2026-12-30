print("masukkan angka pertama:")
pertama = int(input())
print("masukkan angka kedua")
kedua = int(input())
print("masukkan anka ketiga")
ketiga = int(input())
if pertama > kedua and pertama > ketiga:
    print(pertama)
elif kedua > pertama and kedua > ketiga:
    print(kedua)
elif ketiga > pertama and ketiga > kedua:
    print(ketiga)