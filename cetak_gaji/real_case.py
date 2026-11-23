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

        if panggil_nik["jabatan"] == "Teknisi":
            tarif = 30000
        elif panggil_nik["jabatan"] == "Administrasi":
            tarif = 25000
        elif panggil_nik["jabatan"] == "Supervisor":
            tarif = 50000
        else:
            print("Jabtan tidak ada")
            return False

        if jam_kerja > 160:
            jam_normal = 160
            lembur = jam_kerja - jam_normal
        else:
            jam_normal = jam_kerja
            lembur = 0

        gaji = jam_normal * tarif
        bonus = gaji * lembur * 1.5
        subtotal = gaji + bonus

        pajak = subtotal * 0.05

        total_gaji = subtotal - pajak

        print(f"jam kerja {jam_kerja}")
        print(f"jam normal {jam_normal}")
        print(f"lembur {lembur} jam")
        print(f"gaji awal {gaji}")
        print(f"gaji awal + bonus {bonus}")
        print(f"gaji awal sebelum pajak {subtotal}")
        print(f"gaji setelah pajak {total_gaji}")


        
    else:
        print("karyawan tidak ditemukan")

penggajian()