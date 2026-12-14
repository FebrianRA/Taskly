
import json
import os

FILE_JSON = "tasks.json"


# Membaca data tugas dari file JSON
def baca_tugas():
    if os.path.exists(FILE_JSON):
        with open(FILE_JSON, "r") as file:
            return json.load(file)
    return []


# Menyimpan data tugas ke file JSON
def simpan_tugas(daftar_tugas):
    with open(FILE_JSON, "w") as file:
        json.dump(daftar_tugas, file, indent=4)


# Menampilkan menu utama
def tampilkan_menu():
    print("\n==========================")
    print("        TASKLY APP")
    print("==========================")
    print("1. Tambah Tugas")
    print("2. Lihat Daftar Tugas")
    print("3. Tandai Tugas Selesai")
    print("4. Hapus Tugas")
    print("5. Edit Tugas")
    print("6. Ringkas Tugas")
    print("7. Keluar")
    print("==========================")


# Menambahkan tugas baru
def tambah_tugas(daftar_tugas):
    nama = input("Masukkan nama tugas: ").strip()

    if nama == "":
        print("Nama tugas tidak boleh kosong!")
        return

    tugas = {
        "nama": nama,
        "selesai": False
    }

    daftar_tugas.append(tugas)
    simpan_tugas(daftar_tugas)

    print("Tugas berhasil ditambahkan!")


# Menampilkan semua tugas
def lihat_tugas(daftar_tugas):
    print("\n===== DAFTAR TUGAS =====")

    if len(daftar_tugas) == 0:
        print("Belum ada tugas.")
        return

    for i, tugas in enumerate(daftar_tugas, start=1):
        if tugas["selesai"]:
            status = "Selesai"
        else:
            status = "Belum selesai"

        print(f"{i}. {tugas['nama']} - {status}")


# Menandai tugas selesai
def tandai_selesai(daftar_tugas):
    lihat_tugas(daftar_tugas)

    if len(daftar_tugas) == 0:
        return

    try:
        nomor = int(input("Masukkan nomor tugas: "))

        if 1 <= nomor <= len(daftar_tugas):
            daftar_tugas[nomor - 1]["selesai"] = True
            simpan_tugas(daftar_tugas)
            print("Tugas berhasil ditandai selesai!")
        else:
            print("Nomor tugas tidak ditemukan!")

    except ValueError:
        print("Masukkan nomor berupa angka!")


# Menghapus tugas
def hapus_tugas(daftar_tugas):
    lihat_tugas(daftar_tugas)

    if len(daftar_tugas) == 0:
        return

    try:
        nomor = int(input("Masukkan nomor tugas yang ingin dihapus: "))

        if 1 <= nomor <= len(daftar_tugas):
            tugas = daftar_tugas.pop(nomor - 1)
            simpan_tugas(daftar_tugas)
            print(f"Tugas '{tugas['nama']}' berhasil dihapus!")
        else:
            print("Nomor tugas tidak ditemukan!")

    except ValueError:
        print("Masukkan nomor berupa angka!")


# Mengedit tugas
def edit_tugas(daftar_tugas):
    lihat_tugas(daftar_tugas)

    if len(daftar_tugas) == 0:
        return

    try:
        nomor = int(input("Masukkan nomor tugas yang ingin diedit: "))

        if 1 <= nomor <= len(daftar_tugas):
            nama_baru = input("Masukkan nama tugas baru: ").strip()

            if nama_baru == "":
                print("Nama tugas tidak boleh kosong!")
                return

            daftar_tugas[nomor - 1]["nama"] = nama_baru
            simpan_tugas(daftar_tugas)

            print("Tugas berhasil diperbarui!")

        else:
            print("Nomor tugas tidak ditemukan!")

    except ValueError:
        print("Masukkan nomor berupa angka!")


# Ringkasan tugas
def ringkasan_tugas(daftar_tugas):
    total = len(daftar_tugas)
    selesai = 0

    for tugas in daftar_tugas:
        if tugas["selesai"]:
            selesai += 1

    belum_selesai = total - selesai

    print("\n===== RINGKASAN TUGAS =====")
    print(f"Total tugas       : {total}")
    print(f"Tugas selesai     : {selesai}")
    print(f"Belum selesai     : {belum_selesai}")


# Program utama
daftar_tugas = baca_tugas()

while True:
    tampilkan_menu()

    pilihan = input("Pilih menu (1-7): ")

    if pilihan == "1":
        tambah_tugas(daftar_tugas)

    elif pilihan == "2":
        lihat_tugas(daftar_tugas)

    elif pilihan == "3":
        tandai_selesai(daftar_tugas)

    elif pilihan == "4":
        hapus_tugas(daftar_tugas)

    elif pilihan == "5":
        edit_tugas(daftar_tugas)

    elif pilihan == "6":
        ringkasan_tugas(daftar_tugas)

    elif pilihan == "7":
        print("Terima kasih telah menggunakan Taskly!")
        break

    else:
        print("Pilihan tidak valid!")
