def cek_kelayakan(status, ram):
    return status == "Normal" and ram >= 8

jumlah = int(input("Jumlah PC yang akan didata : "))
data_pc = []

for i in range(1, jumlah + 1):
    print(f"--- Data PC ke-{i} ---")
    nama_pc = input("Nama PC        : ")
    status = input("Status (Normal/Rusak) : ")
    ram = input("Kapasitas RAM (GB)    : ")
    data_pc.append([nama_pc, status, ram])

print("\n=== HASIL EVALUASI INVENTARIS ===")
for pc in data_pc:
    nama_pc, status, ram = pc
    try:
        layak = cek_kelayakan(status, float(ram))
        keterangan = "Layak" if layak else "Tidak Layak"
    except ValueError:
        keterangan = "Format RAM Kacau"

    hasil = '{ "PC": "' + nama_pc + '", "Status": "' + keterangan + '" }'
    print(hasil)
    