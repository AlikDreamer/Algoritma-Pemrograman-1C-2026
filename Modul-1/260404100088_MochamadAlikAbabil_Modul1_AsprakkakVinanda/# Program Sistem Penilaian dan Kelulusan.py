# =====================================================
# Kasus 3 - Sistem Tarif Parkir Berjenjang
# =====================================================

import math

# 1. Menerima input jenis kendaraan
jenis_kendaraan = input("Masukkan jenis kendaraan (Motor/Mobil): ").strip().lower()

# 2. Menerima input waktu masuk dan waktu keluar (jam dan menit)
jam_masuk = int(input("Jam masuk (0-23): "))
menit_masuk = int(input("Menit masuk (0-59): "))
jam_keluar = int(input("Jam keluar (0-23): "))
menit_keluar = int(input("Menit keluar (0-59): "))

# 3. Menghitung lama parkir dalam menit
total_menit_masuk = jam_masuk * 60 + menit_masuk
total_menit_keluar = jam_keluar * 60 + menit_keluar
lama_parkir_menit = total_menit_keluar - total_menit_masuk

# Jika waktu keluar melewati tengah malam
if lama_parkir_menit < 0:
    lama_parkir_menit += 24 * 60

# 4. Pembulatan ke atas menjadi jumlah jam penuh
lama_parkir_jam = math.ceil(lama_parkir_menit / 60)
if lama_parkir_jam == 0:
    lama_parkir_jam = 1

# 5. Menentukan tarif berasarkan jenis kendaraan
if jenis_kendaraan == "motor":
    tarif_jam_pertama = 2000
    tarif_jam_berikutnya = 1000
elif jenis_kendaraan == "mobil":
    tarif_jam_pertama = 5000
    tarif_jam_berikutnya = 2000
else:
    tarif_jam_pertama = 0
    tarif_jam_berikutnya = 0
    print("Jenis kendaraan tidak dikenali!")

# 6. Menghitung total biaya parkir
if lama_parkir_jam <= 1:
    total_biaya = tarif_jam_pertama
else:
    total_biaya = tarif_jam_pertama + (lama_parkir_jam - 1) * tarif_jam_berikutnya

# 7. Menampilkan hasil
print("\n===== HASIL PERHITUNGAN TARIF PARKIR =====")
print(f"Jenis Kendaraan : {jenis_kendaraan.capitalize()}")
print(f"Waktu Masuk     : {jam_masuk:02d}:{menit_masuk:02d}")
print(f"Waktu Keluar    : {jam_keluar:02d}:{menit_keluar:02d}")
print(f"Lama Parkir     : {lama_parkir_jam} jam (dibulatkan ke atas)")
print(f"Total Biaya     : Rp {total_biaya:,}".replace(",", "."))