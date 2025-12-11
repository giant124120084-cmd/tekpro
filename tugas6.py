print("=== Program Cek Bilangan Ganjil/Genap ===")
print("Ketik sebuah angka bulat (contoh: 4, 11, 100)")

while True:
    # 1. Meminta input
    input_user = input("\nMasukkan bilangan bulat: ")

    # 2. Validasi Input (Pastikan yang dimasukkan adalah integer/bilangan bulat)
    try:
        # Konversi ke integer
        bilangan = int(input_user)
        
        # 3. Logika Penentuan Ganjil/Genap menggunakan Modulus (%)
        # Jika sisa bagi dengan 2 adalah 0, maka itu Genap
        if bilangan % 2 == 0:
            print("-" * 40)
            print(f"✅ Angka {bilangan} adalah Bilangan GENAP.")
            print("-" * 40)
        else:
            print("-" * 40)
            print(f"✅ Angka {bilangan} adalah Bilangan GANJIL.")
            print("-" * 40)
            
        # Keluar dari loop setelah sukses
        break

    except ValueError:
        # Pesan error jika input bukan bilangan bulat (misal huruf atau angka desimal)
        print(f"⚠️  Error: '{input_user}' bukan bilangan bulat yang valid!")
        print("Silakan coba lagi, jangan gunakan koma atau huruf.")