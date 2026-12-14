# Program Pelanggan Toko Bu Lastri (pola Fibonacci)
def pelanggan(n):
   
    if n == 1 or n == 2:
        return 1
    return pelanggan(n - 1) + pelanggan(n - 2)

hari = int(input("Masukkan hari ke-N : "))
while hari <= 0:
    print("N harus bilangan bulat positif!")
    hari = int(input("Masukkan hari ke-N : "))

print("Jumlah pelanggan pada hari ke-" + str(hari) + " :", pelanggan(hari))