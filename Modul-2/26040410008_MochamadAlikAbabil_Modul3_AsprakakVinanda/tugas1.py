# Program Kasir Terminal Bus Sidoarjo
jumlah_penumpang = 0
total_pendapatan = 0
total_jarak = 0
jarak_terjauh = 0

while True:
    jarak = int(input("Jarak penumpang (km), ketik 0 untuk selesai : "))

    if jarak == 0:
        break
    if jarak < 0:
        print("Jarak tidak valid, ulangi!")
        continue

    jumlah_penumpang += 1

    # tarif berdasarkan jarak
    if jarak <= 5:
        tarif = 3000
    elif jarak <= 15:
        tarif = 3000 + (jarak - 5) * 1000
    else:
        tarif = 13000 + (jarak - 15) * 500

    # diskon 50% untuk penumpang ke-5, ke-10, dst
    if jumlah_penumpang % 5 == 0:
        tarif = tarif // 2

    print("Tarif penumpang ke", jumlah_penumpang, ": Rp", tarif)

    total_pendapatan += tarif
    total_jarak += jarak
    if jarak > jarak_terjauh:
        jarak_terjauh = jarak

# rekap akhir
rata_rata = 0
if jumlah_penumpang > 0:
    rata_rata = total_jarak / jumlah_penumpang

print("Jumlah penumpang :", jumlah_penumpang)
print("Total pendapatan : Rp", total_pendapatan)
print("Jarak terjauh    :", jarak_terjauh, "km")
print("Rata-rata jarak  :", rata_rata, "km")