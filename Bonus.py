gaji = float(input("masukan gaji karyawan: "))
lama_kerja = float(input("masukan lama kerja (tahun): "))

if lama_kerja >= 10:
    bonus = gaji * 0.25
elif lama_kerja >= 5:
    bonus = gaji * 0.15
elif lama_kerja >= 1:
    bonus = gaji * 0.05 
else:
    bonus = 0 

print("bonus yang diterima karyawan adalah: ", bonus)