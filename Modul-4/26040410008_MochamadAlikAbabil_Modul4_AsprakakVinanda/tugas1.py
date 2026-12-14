jumlah_baris = int(input("Masukkan jumlah baris lampu: "))
jumlah_lampu = int(input("Masukkan jumlah lampu setiap baris: "))

for baris in range(1, jumlah_baris + 1):
    print("\nBaris ke-", baris)

    for nomor in range(1, jumlah_lampu +1 ):
        if nomor % 5 == 0:
            print("  Lampu", nomor, ": mengalami gangguan")
        else:
            print("  Lampu", nomor, ": berfungsi normal")

print("\nSemua lampu sudah diperiksa.")
print("Silakan periksa sumber listrik utama taman!")