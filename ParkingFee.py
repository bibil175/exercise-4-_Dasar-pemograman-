jenis_kendaraan = input("masukan jenis kendaraan (motor/ mobil/ bus): ")
lama_parkir = int(input("masukan lama parkir (jam): "))

if jenis_kendaraan == "motor":
    biaya_awal = 1
    biaya_tambahan = 0.5
elif jenis_kendaraan == "mobil":
    biaya_awal = 2
    biaya_tambahan = 1
elif jenis_kendaraan == "bus":
    biaya_awal = 3
    biaya_tambahan = 2

if lama_parkir <= 1:
    total_biaya = biaya_awal
else :
    total_biaya = biaya_awal + (lama_parkir-1) * biaya_tambahan

print("total biaya parkir yang harus dibayar: ", total_biaya)