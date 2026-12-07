# Tugas Praktikum Week 12
# File I/O: Reading and Writing Text Files

# ============================================================
# BAGIAN 1: KONFIGURASI
# ============================================================

NAMA_FILE = "data_nilai.txt"

# ================================================================
# BAGIAN 2: OPERASI FILE
# ================================================================

def simpan_data(nim, nama, nilai):
    """Menambahkan satu baris data ke dalam file (Mode Append)"""
    with open(NAMA_FILE, "a") as file:
        file.write(f"{nim},{nama},{nilai:g}\n")

def ambil_semua_data():
    """Membaca file baris per baris dan mengembalikannya sebagai list of list"""
    daftar_data = []
    try:
        with open(NAMA_FILE, "r") as file:
            for baris in file:
                baris = baris.strip()
                if baris == "":
                    continue  
                bagian = baris.split(",")
                if len(bagian) == 3:
                    nim, nama, nilai = bagian
                    daftar_data.append([nim, nama, float(nilai)])
        return daftar_data

    except FileNotFoundError:
        return None

# ================================================================
# BAGIAN 3: ANTARMUKA PENGGUNA (UI) DAN ALUR PROGRAM UTAMA
# ================================================================

def menu_tambah_data():
    """Fungsi UI untuk menangani input user saat menambah data"""
    print("\n--- TAMBAH DATA NILAI ---")

    nim = input("Masukkan NIM  : ").strip()
    if nim == "":
        print("[ERROR] NIM tidak boleh kosong!")
        return

    nama = input("Masukkan Nama : ").strip()
    if nama == "":
        print("[ERROR] Nama tidak boleh kosong!")
        return
    nama = nama.replace(",", " ")

    while True:
        try:
            nilai = float(input("Masukkan Nilai : "))
            break
        except ValueError:
            print("[ERROR] Input tidak valid. Masukkan nilai berupa angka (contoh: 85.5).")

    simpan_data(nim, nama, nilai)
    print(f"[SUKSES] Data {nama} berhasil disimpan ke {NAMA_FILE}.")

def menu_lihat_data():
    """Fungsi UI untuk menampilkan data yang sudah dibaca dari file"""
    print("\n--- DAFTAR NILAI MAHASISWA ---")

    daftar_data = ambil_semua_data()

    if daftar_data is None:
        print(f"[INFO] File {NAMA_FILE} belum ada. Tambah data terlebih dahulu.")
        return

    if len(daftar_data) == 0:
        print("[INFO] File masih kosong, belum ada data nilai.")
        return

    print("-" * 55)
    print(f"{'No':<4} | {'NIM':<12} | {'Nama':<20} | {'Nilai':>6}")
    print("-" * 55)

    total_nilai = 0
    for i, data in enumerate(daftar_data, start=1):
        nim, nama, nilai = data
        print(f"{i:<4} | {nim:<12} | {nama:<20} | {nilai:>6.1f}")
        total_nilai += nilai

    print("-" * 55)

    # Menghitung rata-rata nilai semua mahasiswa
    rata_rata = total_nilai / len(daftar_data)
    print(f"Jumlah Mahasiswa : {len(daftar_data)}")
    print(f"Rata-rata Nilai  : {rata_rata:.2f}")

def jalankan_program():
    """Fungsi utama pengendali menu (Main Loop)"""
    while True:
        print("\n" + "=" * 35)
        print("   APLIKASI DATA NILAI MAHASISWA")
        print("=" * 35)
        print("1. Tambah Data")
        print("2. Lihat Data")
        print("3. Keluar")
        print("=" * 35)

        pilihan = input("Pilih menu (1-3): ").strip()

        if pilihan == '1':
            menu_tambah_data()
        elif pilihan == '2':
            menu_lihat_data()
        elif pilihan == '3':
            print("\nTerima kasih! Program selesai.")
            break
        else:
            print("\n[ERROR] Pilihan tidak valid. Masukkan angka 1-3.")

if __name__ == "__main__":
    jalankan_program()