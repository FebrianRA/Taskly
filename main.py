
def tampilkan_menu():
    print("\n==========================")
    print("       TASKLY APP")
    print("==========================")
    print("1. Tambah Tugas")
    print("2. Lihat Daftar Tugas")
    print("3. Tandai Tugas Selesai")
    print("4. Hapus Tugas")
    print("5. Keluar")
    print("==========================")


while True:
    tampilkan_menu()

    pilihan = input("Pilih menu (1-5): ")

    if pilihan == "1":
        print("Menu Tambah Tugas")
    elif pilihan == "2":
        print("Menu Lihat Daftar Tugas")
    elif pilihan == "3":
        print("Menu Tandai Tugas Selesai")
    elif pilihan == "4":
        print("Menu Hapus Tugas")
    elif pilihan == "5":
        print("Terima kasih telah menggunakan Taskly!")
        break
    else:
        print("Pilihan tidak valid!")
