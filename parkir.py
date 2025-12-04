# parkir.py

from database import parkir_list
from tarif import hitung_tarif

def kendaraan_masuk(nomor_plat, jenis, jam_masuk):
    data = {
        "plat": nomor_plat,
        "jenis": jenis,
        "jam_masuk": jam_masuk
    }
    parkir_list.append(data)
    print(f"Kendaraan {nomor_plat} berhasil dicatat masuk.")

def kendaraan_keluar(nomor_plat, jam_keluar):
    for kendaraan in parkir_list:
        if kendaraan["plat"] == nomor_plat:
            durasi = jam_keluar - kendaraan["jam_masuk"]
            tarif = hitung_tarif(durasi)
            
            parkir_list.remove(kendaraan)

            print("\n=== Struk Parkir ===")
            print(f"Nomor Plat : {nomor_plat}")
            print(f"Jenis      : {kendaraan['jenis']}")
            print(f"Durasi     : {durasi} jam")
            print(f"Biaya      : Rp {tarif}")
            return

    print("Kendaraan tidak ditemukan!")

def tampilkan_kendaraan():
    if not parkir_list:
        print("Tidak ada kendaraan yang sedang parkir.")
        return
    
    print("\n=== Daftar Kendaraan Parkir ===")
    for k in parkir_list:
        print(f"{k['plat']} | {k['jenis']} | Masuk jam {k['jam_masuk']}")