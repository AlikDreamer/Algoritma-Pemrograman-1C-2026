# Program Cek Palindrom
def cek_palindrom(kata):
    kata = kata.lower()          
    return kata == kata[::-1]    

kata = input("Masukkan kata : ")

if cek_palindrom(kata):
    print("Hasil : kata", kata, "adalah palindrom (True)")
else:
    print("Hasil : kata", kata, "bukan palindrom (False)")
