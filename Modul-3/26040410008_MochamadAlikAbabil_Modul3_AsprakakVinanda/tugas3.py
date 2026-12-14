# Program Pengelolaan Nilai Mahasiswa (10 mahasiswa)
jumlah_mhs = 2
jumlah_A = 0
jumlah_B = 0
jumlah_C = 0
jumlah_D = 0
jumlah_E = 0
total_nilai = 0
nilai_tertinggi = -1
nilai_terendah = 101
nama_tertinggi = ""
nama_terendah = ""

print("=== PENGELOLAAN NILAI MAHASISWA ===")
for i in range(1, jumlah_mhs + 1):
    print(f"--- Mahasiswa ke-{i} ---")
    nama = input("Nama        : ")
    tugas = float(input("Nilai Tugas : "))
    uts = float(input("Nilai UTS   : "))
    uas = float(input("Nilai UAS   : "))

    # nilai akhir: tugas 30%, UTS 30%, UAS 40%
    nilai_akhir = tugas * 0.3 + uts * 0.3 + uas * 0.4

    # menentukan kategori nilai
    if nilai_akhir >= 85:
        kategori = "A"
        jumlah_A += 1
    elif nilai_akhir >= 75:
        kategori = "B"
        jumlah_B += 1
    elif nilai_akhir >= 65:
        kategori = "C"
        jumlah_C += 1
    elif nilai_akhir >= 50:
        kategori = "D"
        jumlah_D += 1
    else:
        kategori = "E"
        jumlah_E += 1

    print(f"Hasil : {nama} | Tugas {tugas:g} | UTS {uts:g} | UAS {uas:g}"
          f" | Akhir {nilai_akhir:.2f} | Kategori {kategori}")

    total_nilai += nilai_akhir
    if nilai_akhir > nilai_tertinggi:
        nilai_tertinggi = nilai_akhir
        nama_tertinggi = nama
    if nilai_akhir < nilai_terendah:
        nilai_terendah = nilai_akhir
        nama_terendah = nama

print("\n=== REKAP NILAI ===")
print("Jumlah mahasiswa kategori A :", jumlah_A)
print("Jumlah mahasiswa kategori B :", jumlah_B)
print("Jumlah mahasiswa kategori C :", jumlah_C)
print("Jumlah mahasiswa kategori D :", jumlah_D)
print("Jumlah mahasiswa kategori E :", jumlah_E)
print(f"Nilai akhir tertinggi : {nilai_tertinggi:.2f} ({nama_tertinggi})")
print(f"Nilai akhir terendah  : {nilai_terendah:.2f} ({nama_terendah})")
print(f"Rata-rata nilai akhir : {total_nilai / jumlah_mhs:.2f}")