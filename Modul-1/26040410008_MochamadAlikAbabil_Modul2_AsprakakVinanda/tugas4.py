#pintu garasi markas CIA
pin = int(input("Masukkan 3 digit PIN: "))
jam = int(input("Masukkan jam kedatangan (0-23): "))
#memisahkan digit secara matematis
digit1 = pin // 100
digit2 = (pin // 10) % 10
digit3 = pin % 10
print("Digit pertama :", digit1)
print("Digit kedua :", digit2)
print("Digit ketiga :", digit3)
#status akses pintu garasi (if bersarang)
if pin % 5 == 0:
    if jam < 12:
        print("Garasi Pagi Terbuka")
    else:
        print("Garasi Malam Terbuka, Lampu Dinyalakan")
elif pin % 2 == 0:
    if digit1 + digit3 == digit2:
        print("Garasi VIP Terbuka Khusus Bos")
    else:
        print("Kode Genap Ditolak, Alarm Berbunyi!")
else:
    print("Akses Ditolak")
#status CCTV dengan ternary operator
cctv = "Mode Malam Merekam" if jam > 18 else "Mode Siang Standby"
print("Status CCTV :", cctv)