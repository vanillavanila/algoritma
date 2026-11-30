import datetime
data_karyawan = {
    12345: {"nik": "12345", "nama": "Indra", "jabatan": "Teknisi"},
    23456: {"nik": "23456", "nama": "Ramadani", "jabatan": "Administrasi"},
    34567: {"nik": "34567", "nama": "Draa", "jabatan": "Supervisor"}
}

print("=" * 30)
print("|-|" * 10)
print("SILAHKAN MASUKAN DATA KARYAWAN")
print("|-|" * 10)
print("=" * 30)

def penggajian():

    try:
        nik = int(input("Masukan NIK: "))
    except ValueError:
        print("NIK hanya berupa angka! ")
        return True

    if nik in data_karyawan:

        panggil_nik = data_karyawan[nik]
        print(f"Karyawan dengan NIK {panggil_nik['nik']} ditemukan")
        print("=" *30)
        print("=== Data lengkap ===")
        print(f"Nama: {panggil_nik['nama']}")
        print(f"Jabatan: {panggil_nik['jabatan']}")
        print("=" *30)
        try:
            jam_kerja = int(input("Masukan jam kerja: "))
        except ValueError:
            print("Masukan angka saja! ")
            return True

        jam_ketentuan = 160
        if panggil_nik["jabatan"] == "Teknisi":
            tarif = 30000
        elif panggil_nik["jabatan"] == "Administrasi":
            tarif = 25000
        elif panggil_nik["jabatan"] == "Supervisor":
            tarif = 50000
        else:
            print("Jabtan tidak ada")
            return False

        lama_kerja  = jam_kerja
        if jam_kerja > 160:
            jam_normal = 160
            lembur = lama_kerja - 160
        else:
            jam_normal = lama_kerja
            lembur = 0

        gaji_pokok = jam_normal * tarif
        tarif_lembur = tarif * 1.5
        upah_lembur = lembur * tarif_lembur

        subtotal = gaji_pokok + upah_lembur
        pajak = subtotal * 0.05
        total_gaji = subtotal - pajak

        print(f"jam kerja {jam_kerja}")
        print(f"jam normal {jam_ketentuan}")
        print(f"lembur {lembur} jam")
        print(f"gaji awal {gaji_pokok}")
        print(f"gaji awal + bonus {upah_lembur}")
        print(f"pajak {pajak}")
        print(f"gaji awal sebelum pajak {subtotal}")
        print(f"gaji setelah pajak {total_gaji}")
    
    else:
        print("karyawan tidak ditemukan")
        return True

while True:
    lanjut = penggajian()

    question = input("Lanjut apa nggak? (y/n): ")

    if question == 'n':
        print("Makasih!")
        break