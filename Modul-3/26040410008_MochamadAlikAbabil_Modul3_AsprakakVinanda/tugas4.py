# Program Seleksi Awal Penerima Beasiswa
kuota_penuh = 3
jumlah_penuh = 0
jumlah_sebagian = 0
jumlah_tidak = 0
jumlah_ipk_kurang = 0
diproses = 0

print("=== SELEKSI AWAL PENERIMA BEASISWA ===")
for i in range(1, 11):
    print(f"--- Mahasiswa ke-{i} ---")
    nama = input("Nama                       : ")
    ipk = float(input("IPK                        : "))
    penghasilan = int(input("Penghasilan orang tua/bln  : Rp"))
    diproses += 1

    # IPK < 3,00 : lewati mahasiswa ini
    if ipk < 3.00:
        print(f"Hasil : {nama} tidak memenuhi syarat (IPK < 3,00)")
        jumlah_ipk_kurang += 1
        continue

    # seleksi berdasarkan penghasilan orang tua
    if penghasilan <= 3000000:
        print(f"Hasil : {nama} mendapat BEASISWA PENUH")
        jumlah_penuh += 1
    elif penghasilan <= 5000000:
        print(f"Hasil : {nama} mendapat BEASISWA SEBAGIAN")
        jumlah_sebagian += 1
    else:
        print(f"Hasil : {nama} TIDAK mendapat beasiswa")
        jumlah_tidak += 1

    # kuota beasiswa penuh terpenuhi : hentikan seleksi
    if jumlah_penuh == kuota_penuh:
        print("\nKuota beasiswa penuh (3 mahasiswa) telah terpenuhi.")
        print("Proses seleksi dihentikan.")
        break

print("\n=== REKAP SELEKSI ===")
print("Mahasiswa yang diproses       :", diproses)
print("Beasiswa penuh                :", jumlah_penuh)
print("Beasiswa sebagian             :", jumlah_sebagian)
print("Tidak mendapat beasiswa       :", jumlah_tidak)
print("Tidak memenuhi syarat IPK     :", jumlah_ipk_kurang)
