n = int(input("Masukkan bilangan bulat positif n: "))
jarak = 2
for i in range(1, n + 1 ):
    for j in range(1, n + 1):
        print(j, end="")

    for s in range(2 * (n - i) + jarak):
        print(" ", end="")

    for j in range(i, 0, - 1 ):
        print(j, end="")
    print()