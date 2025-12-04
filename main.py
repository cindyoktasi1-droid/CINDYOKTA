# main.py

from parkir import kendaraan_masuk, kendaraan_keluar, tampilkan_kendaraan

def menu():
    while True:
        print("\n=== Sistem Parkir ===")
        print("1. Kendaraan Masuk")
        print("2. Kendaraan Keluar")
        print("3. Lihat Daftar Kendaraan Parkir")
        print("4. Keluar")

        pilih = input("Pilih menu: ")

        if pilih == "1":
            plat = input("Nomor plat: ")
            jenis = input("Jenis kendaraan (Mobil/Motor): ")
            jam = int(input("Jam masuk (angka): "))
            kendaraan_masuk(plat, jenis, jam)

        elif pilih == "2":
            plat = input("Nomor plat kendaraan keluar: ")
            jam = int(input("Jam keluar (angka): "))
            kendaraan_keluar(plat, jam)

        elif pilih == "3":
            tampilkan_kendaraan()

        elif pilih == "4":
            print("Program selesai.")
            break

        else:
            print("Pilihan tidak valid!")

if __name__ == "__main__":
    menu()