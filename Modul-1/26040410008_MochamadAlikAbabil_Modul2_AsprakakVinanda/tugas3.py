#monitoring reaktor chernobyl
suhu = int(input("Masukkan suhu reaktor (Celcius): "))
tekanan = int(input("Masukkan tekanan gas (Bar): "))
print("Suhu reaktor :", suhu, "Celcius")
print("Tekanan gas  :", tekanan, "Bar")

#status bahaya reaktor (if bersarang)
if suhu > 1000:
    if tekanan > 50:
        print("MELTDOWN! SEGERA EVAKUASI!")
    else:
        print("Bahaya Suhu: Segera Turunkan Daya!")
elif suhu > 500:
    if tekanan > 30:
        print("Peringatan: Tekanan Tidak Stabil")
    else:
        print("Operasi Reaktor Normal")
else:
    print("Reaktor Belum Cukup Panas")

#status pompa air dengan ternary operator
pompa = "Pompa Maksimal" if suhu > 800 else "Pompa Normal"
print("Status pompa :", pompa)
