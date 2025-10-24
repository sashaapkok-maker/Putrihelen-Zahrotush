# Aplikasi Pengingat Rutinitas Harian
# Tema: Membantu Anda mengelola tugas sehari-hari untuk hidup lebih sehat dan produktif.

def tampilkan_tugas(tugas):
    print("\n=== Daftar Tugas Harian ===")
    if not tugas:
        print("Tidak ada tugas. Tambahkan tugas baru!")
    else:
        for i, (tugas_item, selesai) in enumerate(tugas, 1):
            status = "[✓]" if selesai else "[ ]"
            print(f"{i}. {status} {tugas_item}")

def main():
    tugas = [
        ("Minum 8 gelas air", False),
        ("Berolahraga selama 30 menit", False),
        ("Makan sayur dan buah", False),
        ("Istirahat mata setiap jam", False),
        ("Baca buku 15 menit", False)
    ]  # Daftar awal, bisa diubah
    
    while True:
        tampilkan_tugas(tugas)
        print("\nPilih opsi:")
        print("1. Tambah tugas")
        print("2. Hapus tugas")
        print("3. Tandai selesai")
        print("4. Keluar")
        
        pilihan = input("Masukkan pilihan (1-4): ").strip()
        
        if pilihan == "1":
            tugas_baru = input("Masukkan tugas baru: ").strip()
            if tugas_baru:
                tugas.append((tugas_baru, False))
                print("Tugas ditambahkan!")
            else:
                print("Tugas tidak boleh kosong.")
        
        elif pilihan == "2":
            if not tugas:
                print("Tidak ada tugas untuk dihapus.")
                continue
            try:
                nomor = int(input("Masukkan nomor tugas yang ingin dihapus: ")) - 1
                if 0 <= nomor < len(tugas):
                    tugas.pop(nomor)
                    print("Tugas dihapus!")
                else:
                    print("Nomor tidak valid.")
            except ValueError:
                print("Masukkan nomor yang benar.")
        
        elif pilihan == "3":
            if not tugas:
                print("Tidak ada tugas untuk ditandai.")
                continue
            try:
                nomor = int(input("Masukkan nomor tugas yang sudah selesai: ")) - 1
                if 0 <= nomor < len(tugas):
                    tugas[nomor] = (tugas[nomor][0], True)
                    print("Tugas ditandai selesai!")
                else:
                    print("Nomor tidak valid.")
            except ValueError:
                print("Masukkan nomor yang benar.")
        
        elif pilihan == "4":
            print("Terima kasih! Semoga hari Saya produktif.")
            break
        
        else:
            print("Pilihan tidak valid. Coba lagi.")

if __name__ == "__main__":
    main()
