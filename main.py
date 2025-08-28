# Studi Kasus 1 (Luas Persegi)

# Input
sisi = float(input("Masukkan sisi(cm): "))

# Proses
luas = sisi * sisi

# Output
print(f"Luas: {luas}cm2")


# Studi Kasus 2 (Luas Segitiga)

# Input
alas = float(input("Masukkan alas: "))
tinggi = float(input("Masukkan tinggi: "))

# Proses
luas = 1/2 * alas * tinggi

# Output
print(f"Luas: {luas}cm2")


# Studi Kasus 3 (Menentukan Ganjil Genap)

# Input
bilangan = int(input("Input bilangan: "))

# Proses
if bilangan % 2 == 0:
    hasil = "Genap"
else:
    hasil = "Ganjil"

# Output
print(f"Bilangan: {bilangan}, Hasil: {hasil}")


# Studi Kasus 4 (Konversi Suhu C -> F)

# Input
celcius = float(input("Input suhu (celcius): "))

# Proses
fahrenheit = (celcius * 9/5) + 32

# Output
print(f"Fahrenheit: {fahrenheit}F")


# Studi Kasus 5 (Rata-Rata 3 Bilangan)

# Input
bilangan_1 = float(input("Input bilangan 1: "))
bilangan_2 = float(input("Input bilangan 2: "))
bilangan_3 = float(input("Input bilangan 3: "))

# Proses
hasil = (bilangan_1 + bilangan_2 + bilangan_3) / 3

# Output
print(f"Rata Rata: {hasil}")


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
