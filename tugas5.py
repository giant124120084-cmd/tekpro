print("=== Konverter Suhu Celcius ke Fahrenheit ===")
print("Ketik angka suhu, misal: 30 atau 25.5")

while True:
    # 1. Meminta input
    input_user = input("\nMasukkan suhu dalam Celcius: ")

    # 2. Validasi Input (Cek apakah input benar-benar angka)
    try:
        # Mencoba mengubah input menjadi float
        celcius = float(input_user)
        
        # Jika berhasil (input benar), jalankan rumus ini:
        fahrenheit = (celcius * 9/5) + 32
        
        # Tampilkan hasil
        print("-" * 40)
        print(f"Suhu {celcius}°C setara dengan {fahrenheit:.2f}°F") # .2f artinya 2 angka di belakang koma
        print("-" * 40)
        
        # Keluar dari loop (berhenti tanya) karena tugas sudah selesai
        break 

    except ValueError:
        # Bagian ini hanya jalan jika input BUKAN angka (error)
        print(f"⚠️  Error: '{input_user}' bukan angka valid!")
        print("Silakan coba lagi, masukkan hanya angka.")