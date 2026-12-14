daftar_anggota = []

print("=== PENDAFTARAN ANGGOTA KLUB ROBOTIKA ===")
print('Ketik "selesai" untuk mengakhiri input nama')
while True:
    nama = input("Nama calon anggota : ")
    if nama.lower() == "selesai":
        break
    daftar_anggota.append(nama)

print("\n=== HASIL EVALUASI PENDAFTARAN ===")
for nama in daftar_anggota:
    if nama.lower() == "admin" or len(nama) < 4:
        print(nama, ": tidak valid")
    else:
        print(nama, ": valid")

print()
penyusup = input("Masukkan nama yang dicurigai sebagai penyusup : ")
if penyusup in daftar_anggota:
    daftar_anggota.remove(penyusup)
    print(penyusup, "berhasil dihapus dari pendaftaran.")
else:
    print(penyusup, "tidak ditemukan dalam pendaftaran, tidak ada yang dihapus.")

print("\nDaftar anggota akhir :", daftar_anggota)