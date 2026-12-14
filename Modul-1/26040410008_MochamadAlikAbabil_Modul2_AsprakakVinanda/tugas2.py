#diskon bertingkat KOPERASI NDESO
total = int(input("Masukkan total belanja (Rp): "))
print("Total belanja awal : Rp", total)

#seleksi diskon dari promo terbesar hingga terkecil
if total % 100000 == 0:
    diskon = 100
elif total % 50000 == 0:
    diskon = 50
elif total % 10000 == 0:
    diskon = 20
elif total >= 200000:
    diskon = 10
else:
    diskon = 0

bayar = total * (100 - diskon) / 100
print("Diskon yang didapat :", diskon, "%")
print("Total yang harus dibayar : Rp", round(bayar))

#status poin dengan ternary operator
poin = "Poin Bertambah" if bayar > 0 else "Tidak Ada Poin"
print("Status poin :", poin)
