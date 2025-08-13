#=====================================
#Program Data Karyawan Perusahaan
#Projek Capstone Modul 2
#=====================================

#Data Awal (Dummy)
data_karyawan = [
    {"id_karyawan": "K001", "nama": "Arya", "jabatan": "Manager", "gaji": 14000000, "alamat": "Jakarta"},
    {"id_karyawan": "K002", "nama": "Sintia", "jabatan": "Staff", "gaji": 7500000, "alamat": "Tangerang"},
    {"id_karyawan": "K003", "nama": "Ardi", "jabatan": "Staff", "gaji": 8500000, "alamat": "Depok"},
    {"id_karyawan": "K004", "nama": "Indah", "jabatan": "Staff", "gaji": 7000000, "alamat": "Bogor"},
    {"id_karyawan": "K005", "nama": "Cahyo", "jabatan": "Staff", "gaji": 7000000, "alamat": "Bekasi"}
]

#-------------------------------------
#READ
#-------------------------------------
def lihat_karyawan():
    if not data_karyawan:
        print("\nData karyawan kosong")
        return
    print("\n===DATA KARYAWAN===")
    for i in data_karyawan:
        print(f"ID: {i['id_karyawan']}, Nama: {i['nama']}, Jabatan: {i['jabatan']}, Gaji: Rp{i['gaji']}, Alamat: {i['alamat']}")
    print(f"Total karyawan:{len(data_karyawan)}")

#-------------------------------------
#CREATE
#-------------------------------------
def tambah_karyawan():
    print("\n===TAMBAH KARYAWAN===")
    id_karyawan = input("Masukkan ID Karyawan:").upper()
    for i in data_karyawan:
        if i["id_karyawan"] == id_karyawan:
            print("❌ ID sudah digunakan!")
            return
    nama = input("Masukkan Nama:")
    jabatan = input("Masukkan Jabatan:")
    gaji = int(input("Masukkan Gaji:"))
    alamat = input("Masukkan Alamat:")

    data_karyawan.append({
        "id_karyawan":id_karyawan,
        "nama":nama,
        "jabatan":jabatan,
        "gaji":gaji,
        "alamat": alamat
    })
    print("✅ Data karyawan berhasil ditambahkan.")

#-----------------------------------
#UPDATE
#-----------------------------------
def ubah_karyawan():
    print("\n===UBAH DATA KARYAWAN====")
    id_karyawan = input("Masukkan ID karyawan yang ingin diubah:").upper()
    for i in data_karyawan:
        if i["id_karyawan"] == id_karyawan:
            print("1. Nama")
            print("2. Jabatan")
            print("3. Gaji")
            print("4. Alamat")
            pilihan = input("Pilih data yang ingin diubah: ")
            if pilihan == "1":
                i["nama"] = input("Nama baru:")
            elif pilihan == "2":
                i["jabatan"] = input("Jabatan baru:")
            elif pilihan == "3":
                i["gaji"] = int(input("Gaji baru:"))
            elif pilihan == "4":
                i["alamat"] = input("Alamat baru:")
            else:
                print("pilihan tidak valid")
                return
            print("✅ Data karyawan berhasil diubah.")
            return
    print("❌ Data karyawan tidak ditemukan.")

#--------------------------------------
#Delete
#--------------------------------------
def hapus_karyawan():
    print("\n===HAPUS DATA KARYAWAN===")
    id_karyawan = input("Masukkan ID Karyawan yang ingin dihapus:").upper()
    for i in data_karyawan:
        if i["id_karyawan"] == id_karyawan:
            konfirmasi = input(f"Yakin hapus {i['nama']}? (y/n):")
            if konfirmasi.lower() == "y":
                data_karyawan.remove(i)
                print("✅ Data karyawan berhasil dihapus.")
            return
    print("❌ Data karyawan tidak ditemukan.")

#--------------------------------------
#FILTER
#--------------------------------------
def filter_jabatan():
    jabatan_dicari = input("\nMasukkan jabatan yang ingin difilter:").lower()
    hasil_filter = list(filter(lambda i: jabatan_dicari in i["jabatan"].lower(), data_karyawan))
    if hasil_filter:
        print("\n===HASIL FILTER===")
        for i in hasil_filter:
            print(f"ID:{i['id_karyawan']}, Nama:{i['nama']}, Jabatan:{i['jabatan']}, Gaji:{i['gaji']}, Alamat:{i['alamat']}")
    else:
        print("❌ Tidak ada karyawan dengan jabatan tersebut.")

#---------------------------------------
#STATISTIK GAJI
#---------------------------------------
def statistik_gaji():
    if not data_karyawan:
        print("/nData Karyawan Kosong.")
        return
    gaji_list = [i['gaji'] for i in data_karyawan]
    print("\n===STATISTIK GAJI====")
    print(f"Gaji Tertinggi: Rp{max(gaji_list)}")
    print(f"Gaji Terrendah: RP{min(gaji_list)}")
    print(f"Rata-rata Gaji: Rp{sum(gaji_list)/len(gaji_list):,.2f}")

#----------------------------------------
#MAIN MENU
#----------------------------------------
def main_menu():
    while True:
        print("\n===MENU DATA KARYAWAN===")
        print("1. Lihat Data Karyawan")
        print("2. Tambah Data Karyawan")
        print("3. Ubah Data Karyawan")
        print("4. Hapus Data Karyawan")
        print("5. Filter Berdasarkan Jabatan")
        print("6. Statistik Gaji")
        print("7. Keluar")

        pilihan = input("Pilih menu:")
        if pilihan == "1":
            lihat_karyawan()
        elif pilihan == "2":
            tambah_karyawan()
        elif pilihan == "3":
            ubah_karyawan()
        elif pilihan == "4":
            hapus_karyawan()
        elif pilihan == "5":
            filter_jabatan()
        elif pilihan == "6":
            statistik_gaji()
        elif pilihan == "7":
            print("Terima kasih telah menggunakan program ini.")
            break
        else:
            print("Pilihan tidak valid.")

#Jalankan Program
main_menu()
            
            