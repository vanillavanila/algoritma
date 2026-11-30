# print("="* 20, "---Mesin kasir portable---", "=" * 20)

# data_karyawan = {
#     "001": {"nama": "terserah", "password": "123"},
#     "002": {"nama": "apapun", "password": "123"},
#     "003": {"nama": "apalah", "password": "123"},
# }

# barang = {
#     "111": {"nama": "Mie POP", "harga": 30000, "stok": 10},
#     "222": {"nama": "POP Mie", "harga": 10000, "stok": 10},
#     "333": {"nama": "Mie", "harga": 20000, "stok": 10},
# }

# def login():
#     try:
#        kode = input("masukan kode: ")
#        password = input("masukan password: ")
#     except ValueError:
#         print("inputan harus valid")
#         return True

#     if kode in data_karyawan and data_karyawan[kode]["password"] == password:
#         sebut_nama = data_karyawan[kode]
#         print("login berhasil..")
#         print(f" selamat datang {sebut_nama['nama']}")
#         return True, sebut_nama
#     else:
#         print("login gagal kode/password salah")
#         return False, None


# def trasnsaksi():
#     keranjang = []
#     print("=== Anda bisa memulai melakukan transaksi sekarang ===")

#     while True:

#         barcode = input("Masukan kode barcode: ")

#         if barcode == 'bayar':
#             break

#         if barcode in barang:
#             print("=" * 30, "Produk berhasil di temukan", "=" * 30)

#             produk = barang[barcode]
#             print(f"=> Nama produk: {produk['nama']}")
#             print(f"=> Stok produk: {produk['stok']}")
#             print(f"=> Harga Satuan produk: {produk['harga']}")
#             try:
#                 jumlah = int(input("Masukan jumlah barang yg ingin di beli: "))
#             except ValueError:
#                 print("input harus berupa angka")
#                 continue

#             if jumlah > produk['stok']:
#                 print("Stok tidak cukup!")
#             elif jumlah == 0:
#                 print("Pembelian tidak boleh kosong")
#             else:
#                 sub = jumlah * produk["harga"]

#                 keranjang.append({
#                     "barcode": barcode,
#                     "nama": produk["nama"],
#                     "harga": produk["harga"],
#                     "qty": jumlah,
#                     "subtotal": sub
#                 })
#                 print("Produk berhasil ditambah")
#         else:
#             print("Produk tidak ditemukan")
#             return False   

#     if len(keranjang) == 0:
#         print("Tidak ada produk yang di beli") 
#         return True

#     total = sum(item['subtotal'] for item in keranjang)

#     print(f"Total yang harus dibayar: (Rp{total})")

#     try:
#         bayar = int(input("Masukan uang: "))
#     except ValueError:
#         print("input harus berupa angka!")
#         return True

#     if bayar < total:
#         print("uang tidak cukup trasnsaksi di batalkan!")
#         return True
#     else:
#         kembalian = bayar - total

#         for item in keranjang:
#             barang[item['barcode']]['stok'] -=item['qty']

#         print("=" *40)

#         for item in keranjang:
#             print(f"{item['nama']}")
#             print(f"{item['qty']} X {item['harga']} = (Rp.{item['subtotal']})")

#         print("-"*32)
#         print(f"TOTAL     : Rp{total}")
#         print(f"BAYAR     : Rp{bayar}")
#         print(f"KEMBALIAN : Rp{kembalian}")
#         print("="*32)
#         print("    TERIMA KASIH ATAS")
#         print("      KUNJUNGAN ANDA")
#         print("="*32)

#         return True


# while True:
#     sukses, kasir = login()

#     if sukses:
#         break

# while True:
#     lanjut = trasnsaksi()
#     pertanyaan = input(f"\n Ingin melakukan transaksi lagi? (y/t)")

#     if pertanyaan.lower() == 't':
#         print(f"Sesi transaksi selesai...Seee You {kasir}")
#         break


# GAJI KARYAWAN

# print("=" * 20, "Hitung gaji portable", "=" * 20)

# karyawan = {
#     1111: {"nik": "1111", "nama": "wowo", "jabatan": "Presiden"},
#     2222: {"nik": "2222", "nama": "bobo", "jabatan": "DPR"},
#     3333: {"nik": "3333", "nama": "bowo", "jabatan": "Gubernur"},
# }


# def penggajian():
#     try:
#         nik = int(input("Masukan nik karyawan: "))
#     except ValueError:
#         print("Inputan NIK harus berupa angka")
#         return True

#     if nik in karyawan:
#         data_karyawan = karyawan[nik]
#         print(f"Karyawan di temukan dengan NIK: {data_karyawan['nik']}, nama: {data_karyawan['nama']}, jabatan: {data_karyawan['jabatan']}")

#         try:
#             jam_kerja = int(input("Masukan jam kerja karyawan: "))
#         except ValueError:
#             print("inputan harus berupa angka!")
#             return True

#         if data_karyawan["jabatan"].lower() == 'presiden':
#             tarif = 200000
#         elif data_karyawan["jabatan"].lower() == 'dpr':
#             tarif = 150000
#         elif data_karyawan["jabatan"].lower() == 'gubernur':
#             tarif = 10000
#         else:
#             print("Jabatan tidak ada")

#         if jam_kerja > 160:
#             jam_normal = 160
#             lembur = jam_kerja - 160
#         else:
#             jam_normal = jam_kerja
#             lembur = 0
        
#         gaji = jam_normal * tarif
#         tarif_lembur = tarif * 1.5
#         bonus = lembur * tarif_lembur

#         sub_gaji = gaji + bonus
#         pajak = sub_gaji * 0.05
#         total = sub_gaji - pajak

#         print(f"=" * 10, "Struk gaji", "=" * 10)
#         print(f"=> Gaji awal: (Rp.{gaji})")
#         print(f"=> Bonus: (Rp.{bonus})")
#         print(f"=> Subtotal: (Rp.{sub_gaji})")
#         print(f"=> Pajak: (Rp.{pajak})")
#         print(f"=> Total keseluruhan: (Rp.{total})")
#         print(f"")

#     else:
#         print(f"Karywan dengan nik {nik} tidak ditemukan!")

# penggajian()



print("Gaji karyawan")

nik = input("masukan NIK: ")
nama = input("masukan nama: ")
jabatan = input("masukan jabatan (admin, montir, teknisi): ")
jam_kerja = int(input("masukan jam kerja: "))

if jabatan == "admin":
    tarif = 25000
    if jam_kerja > 160:
       jam_normal = 160
       lembur = jam_kerja - 160
    else:
        jam_normal = jam_kerja
        lembur = 0
    gaji = jam_normal * tarif
    bonus = lembur * (tarif * 1.5)
    sub_gaji = gaji + bonus
    pajak = sub_gaji * 0.05
    total = sub_gaji - pajak
    print(f"gaji awal {gaji}")
    print(f"gaji awal + bonus {sub_gaji}")
    print(f"Total gaji {total}")
    print(f"pajak {pajak}")
    print(f"bonus {bonus}")
elif jabatan == "montir":
    tarif = 25000
    gaji = jam_kerja * tarif
    if jam_kerja > 160:
        jam_normal = 160
        lembur = jam_kerja - 160
    else:
        jam_normal = jam_kerja
        lembur = 0
    bonus = lembur * (tarif * 1.5)
    sub_gaji = gaji + bonus
    pajak = sub_gaji * 0.05
    total = sub_gaji - pajak
    print(f"gaji awal {gaji}")
    print(f"gaji awal {sub_gaji}")
    print(f"Total gaji {total}")
    print(f"pajak {pajak}")
    print(f"bonus {bonus}")
elif jabatan == "teknisi":
     tarif = 25000
     gaji = jam_kerja * tarif
     if jam_kerja > 160:
        jam_normal = 160
        lembur = jam_kerja - 160
     else:
        jam_normal = jam_kerja
        lembur = 0
     bonus = lembur * (tarif * 1.5)
     sub_gaji = gaji + bonus
     pajak = sub_gaji * 0.05
     total = sub_gaji - pajak
     print(f"gaji awal {gaji}")
     print(f"gaji awal {sub_gaji}")
     print(f"pajak {pajak}")
     print(f"bonus {bonus}")
     print(f"Total gaji {total}")
else:
    print("jabatan tidak ada...")

    