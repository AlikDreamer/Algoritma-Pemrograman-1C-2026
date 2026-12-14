asisten_awal = []
print("=== DATA ASISTEN AWAL ===")
while True:
    nama = input('Nama asisten (ketik "cukup" jika selesai) : ')
    if nama.lower() == "cukup":
        break
    asisten_awal.append(nama)
asisten_awal = tuple(asisten_awal)

tambahan = input("\nNama asisten tambahan yang mendadak bergabung : ")
asisten_akhir = asisten_awal + (tambahan,)

print("\n=== HARI TUGAS ===")
hari_list = []
while True:
    hari = input('Nama hari tugas (ketik "cukup" jika selesai) : ')
    if hari.lower() == "cukup":
        break
    hari_list.append(hari)
hari_tugas = tuple(hari_list)

print("\nAsisten terakhir :", asisten_akhir)
print("Hari tugas       :", hari_tugas)

nama_kecuali = input("\nNama asisten yang dikecualikan : ")
hari_kecuali = input("Hari yang dikecualikan untuk asisten tersebut : ")

print("\n=== KOMBINASI SHIFT ===")
for asisten in asisten_akhir:
    for hari in hari_tugas:
        if asisten == nama_kecuali and hari == hari_kecuali:
            continue
        print(asisten, "-", hari)
        