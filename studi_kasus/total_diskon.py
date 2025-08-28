# Studi Kasus 6 (Total Diskon)

# Input
total_belanja = float(input("Input total belanja: "))

# Proses
diskon = 10/100

if total_belanja >= 100000:
    potongan = total_belanja * diskon
    hasil = total_belanja - potongan
else:
    print("Tidak mendapatkan diskon")

# Output
print(hasil)


total_belanja = float(input("Input total belanja: "))
diskon = float(input("Input diskon: "))

if total_belanja >= 150000:
    print("Selamat! Kamu mendapatkan diskon sebesar", diskon)
    potongan = total_belanja * (total_belanja * diskon)
    print("Kamu hanya membayar:", potongan)
