
while True:
    print("=== MENU UTAMA ===")
    print("1. Tampilkan Biodata")
    print("2. Hitung Luas Persegi")
    print("3. Keluar")

    pilihan = input("Pilih menu (1-3): ")

    if pilihan == "1":
        print("\n--- BIODATA SISWA ---")
        print("Nama  : Oka Pratama")
        print("Kelas : X RPL 2")
        print()

    elif pilihan == "2":
        print("\n--- HITUNG LUAS PERSEGI ---")
        sisi = float(input("Masukkan panjang sisi: "))
        luas = sisi * sisi
        print("Luas persegi =", luas)
        print()

    elif pilihan == "3":
        print("Terima kasih, program selesai.")
        break

    else:
        print("Pilihan tidak valid, silakan coba lagi.\n")