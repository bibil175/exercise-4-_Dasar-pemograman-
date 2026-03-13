gaji = float(input("masukan jumlah gaji: "))
nilai_kredit = float(input("masukan nilai credit score: "))
lama_kerja = int(input("masukan lama kerja (tahun): "))

syarat = 0 
if gaji >= 3000:
    syarat = syarat + 1
if nilai_kredit >= 650:
    syarat = syarat + 1
if lama_kerja >= 2:
    syarat = syarat + 1

if syarat == 3:
    print("pinjaman disetujui")
elif syarat == 2: 
    print("pinjaman disetujui dengan syarat")
else :
    print("pinjaman ditolak")