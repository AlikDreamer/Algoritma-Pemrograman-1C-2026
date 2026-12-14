# Program Menara Lampu Hias (belah ketupat angka)
while True:
    n = int(input("Masukkan tinggi setengah menara n (2-15) : "))
    if 2 <= n <= 15:
        break
    print("Input tidak valid! n harus antara 2 sampai 15.")

print()
# urutan baris: 1, 2, ..., n, n-1, ..., 1
urutan = list(range(1, n + 1)) + list(range(n - 1, 0, -1))

for baris in urutan:
    teks = ""
    for angka in range(1, baris + 1):        
        teks += str(angka % 10) + " "
    for angka in range(baris - 1, 0, -1):    
        teks += str(angka % 10) + " "
    print(" " * (2 * (n - baris)) + teks.strip())   

