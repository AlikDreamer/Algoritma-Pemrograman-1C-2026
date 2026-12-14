GAJI_POKOK = 100000
BONUS_MALAM = 50000

total_gaji = 0

for hari in range(1, 8):
    print("\n=== Hari ke-", hari, "===")

    while True:
        jam_lembur = int(input("Jam lembur: "))
        if jam_lembur < 0 or jam_lembur == 5 or jam_lembur == 7:
            print("Jam lembur tidak sesuai ketentuan, silakan masukkan ulang!")
        else:
            break

    if jam_lembur == 0:
        upah_lembur = 0
    elif jam_lembur <= 3:
        upah_lembur = jam_lembur * 25000
    elif jam_lembur == 4:
        upah_lembur = 100000
    elif jam_lembur == 6:
        upah_lembur = 200000
    elif jam_lembur == 8:
        upah_lembur = 300000
    else:
        print("Jumlah lembur melebihi batas yang ditentukan, upah lembur tidak dihitung.")
        upah_lembur = 0

    shift = input("Shift malam? (y/n): ")
    if shift == "y":
        tambahan = BONUS_MALAM
    else:
        tambahan = 0

    gaji_hari_ini = GAJI_POKOK + upah_lembur + tambahan
    total_gaji = total_gaji + gaji_hari_ini
    print("Gaji hari ke-", hari, ": Rp", gaji_hari_ini)

print("\nTOTAL GAJI MINGGUAN: Rp", total_gaji)