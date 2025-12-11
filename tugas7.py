print("--- Permainan Tebak Angka Rahasia ---")
print("Saya telah menyimpan sebuah angka bulat (antara 1 sampai 20).")
print("Coba tebak angka berapakah itu?")

# 1. Menentukan angka rahasia
angka_rahasia = 17

# 2. Loop terus berjalan sampai tebakan benar
while True:
    input_user = input("\nMasukkan tebakan Anda: ")

    # Validasi input agar program tidak crash jika diisi huruf
    try:
        tebakan = int(input_user)

        # 3. Logika Pengecekan (If-Elif-Else)
        if tebakan == angka_rahasia:
            print("-" * 40)
            print(f"🎉 SELAMAT! Tebakan Anda BENAR. Angkanya adalah {angka_rahasia}.")
            print("-" * 40)
            break # Hentikan loop (keluar dari permainan)
            
        elif tebakan < angka_rahasia:
            print("➡️  Terlalu KECIL! Coba angka yang lebih besar.")
            
        else: # Artinya tebakan > angka_rahasia
            print("➡️  Terlalu BESAR! Coba angka yang lebih kecil.")
            
    except ValueError:
        print(f"⚠️  Error: '{input_user}' bukan angka! Harap masukkan angka bulat.")