# Program Nilai Akhir Mahasiswa dengan Function
def hitung_nilai(nama, tugas, uts, uas):
    nilai_akhir = tugas * 0.3 + uts * 0.3 + uas * 0.4

    if nilai_akhir >= 85:
        grade = "A"
    elif nilai_akhir >= 70:
        grade = "B"
    elif nilai_akhir >= 55:
        grade = "C"
    else:
        grade = "D"

    if grade == "D":
        keterangan = "Tidak Lulus"
    else:
        keterangan = "Lulus"

    print("=== HASIL PERHITUNGAN ===")
    print("Nama        :", nama)
    print(f"Nilai Tugas : {tugas:g}")
    print(f"Nilai UTS   : {uts:g}")
    print(f"Nilai UAS   : {uas:g}")
    print(f"Nilai Akhir : {nilai_akhir:.2f}")
    print("Grade       :", grade)
    print("Keterangan  :", keterangan)

nama = input("Nama mahasiswa : ")
tugas = float(input("Nilai tugas    : "))
uts = float(input("Nilai UTS      : "))
uas = float(input("Nilai UAS      : "))
print()
hitung_nilai(nama, tugas, uts, uas)

