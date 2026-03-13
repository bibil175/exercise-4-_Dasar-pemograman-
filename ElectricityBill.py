usage = float(input("masukan jumlah pemakaian listrik (KWH): "))
if usage <= 100:
    harga = 0.10
elif usage <= 300:
    haga = 0.15
else :
    harga = 0.20

total_bayar = usage * harga 
print("Total tagihan listrik yang harus dibayar adalah: ", total_bayar)