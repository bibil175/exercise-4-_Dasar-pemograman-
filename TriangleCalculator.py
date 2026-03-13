sisi1 = float(input("masukan panjang sisi pertama: "))
sisi2 = float(input("masukan panjang sisi kedua: "))
sisi3 = float(input("masukan panjang sisi ketiga: "))

if sisi1 == sisi2 and sisi2 == sisi3:
    print("segitiga tersebut segitiga sama sisi")
if sisi1 == sisi2 or sisi1 == sisi3 or sisi2 == sisi3:
    print("segitiga tersebut segitiga sama kaki")
else: 
    print("segita tersebut segitiga sembarang")