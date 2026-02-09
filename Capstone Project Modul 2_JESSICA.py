from prettytable import PrettyTable

#====================
# DATA SEWA MOBIL
#====================
# Membuat Format ID menggunakan SM-nomor ID
data_mobil = [
    ["SM-001", "Toyota Avanza", "B 2564 DEF", 300000, "Available"],
    ["SM-002", "Toyota Avanza", "B 2566 DEG", 300000, "Available"],
    ["SM-003", "Toyota Avanza", "B 2569 DEE", 300000, "Not Available"],
    ["SM-004", "Toyota Kijang Innova", "B 2993 SGU", 400000, "Available"],
    ["SM-005", "Toyota Kijang Innova", "B 2995 SGE", 400000, "Available"],
    ["SM-006", "Honda Brio", "B 2267 BFE", 320000, "Available"],
    ["SM-007", "Honda BRV", "B 2234 STU", 330000, "Available"],
    ["SM-008", "Honda BRV", "B 2235 STE", 330000, "Not Available"],
    ["SM-009", "BYD Atto", "B 3352 NDI", 375000, "Not Available"],
    ["SM-010", "BYD Atto", "B 3354 NDO", 375000, "Not Available"],
    ["SM-011", "Wuling Almaz", "B 2876 NDZ", 350000, "Available"],
    ["SM-012", "Wuling Almaz", "B 2877 NDD", 350000, "Not Available"],
]

#====================
# LOOPING MENU SEWA MOBIL
#====================
while True:
    print("""
          === APLIKASI SEWA MOBIL AMANJAYA ===
          1. Show Daftar Mobil
          2. Input Mobil Baru
          3. Update Data Mobil
          4. Hapus Mobil
          5. Cari Mobil (Merk)
          6. Sewa Mobil
          7. Keluar
          """
          )
    try:
        menu = int(input("Pilih Menu (1-7): "))
    except ValueError:
        print("❌ Masukkan angka saja!")
        continue
    #===============
    # MENU 1 - SHOW DAFTAR MOBIL
    #===============
    if menu == 1:
        table = PrettyTable()
        table.field_names = ["ID", "Type Mobil", "No. Plat", "Harga Sewa/Hari", "Status"]
        table.add_rows(data_mobil)
        table.add_autoindex("No")
        print(f"Daftar Mobil\n", table)

    #==============
    # MENU 2 - INPUT MOBIL BARU
    #==============
    elif menu == 2:
        print("\n--- TAMBAH DATA MOBIL ---\n")
        try:
            id_mobil = len(data_mobil)+1
            id_baru = f"SM-{id_mobil:03}"
            type_mobil = input("Masukkan Merk dan Type Mobil: ")
            plat = input("Masukkan Nomor Plat: ")
            harga = int(input("Harga Sewa per Hari (Rp): "))

            data_mobil_baru = [id_baru, type_mobil, plat, harga, 'Available']
            data_mobil.append(data_mobil_baru)
            print(f"\nMobil {type_mobil} berhasil ditambahkan dengan ID: {id_baru} ✅")
        

            table = PrettyTable()
            table.field_names = ["ID", "Type Mobil", "No. Plat", "Harga Sewa/Hari", "Status"]
            table.add_rows(data_mobil)
            table.add_autoindex("No")
            print(f"\nUpdate Data Mobil \n", table)
        except ValueError:
            print("❌ Gagal! Harga harus berupa angka.")

    #==============
    # MENU 3 - UPDATE MOBIL
    #==============
    elif menu == 3:
        table = PrettyTable()
        table.field_names = ["ID", "Type Mobil", "No. Plat", "Harga Sewa/Hari", "Status"]
        table.add_rows(data_mobil)
        table.add_autoindex("No")
        print(f"Daftar Mobil\n", table)

        cari_id = input("Masukkan ID Mobil yang ingin diupdate: ").upper()

        index_target = -1
        for i in range(len(data_mobil)):
            if data_mobil[i][0] == cari_id:
                index_target = i
                break

        if index_target != -1:
            print(f"\nData ditemukan: {data_mobil[index_target][1]}\n")
            print("""
=========== UPDATE DATA ===========
            1. Ubah Type Mobil
            2. Ubah No. Plat
            3. Ubah Harga Sewa
            4. Ubah Status Sewa
            """)
            sub_menu = int(input("Pilih menu yang ingin diubah (1-4): "))
            if sub_menu == 1:
                data_mobil[index_target][1] = input("Masukkan Type Mobil baru: ")
            elif sub_menu == 2:
                data_mobil[index_target][2] = input("Masukkan No. Plat baru: ")
            elif sub_menu == 3:
                data_mobil[index_target][3] = int(input("Masukkan Harga Sewa baru: "))
            elif sub_menu == 4:
                data_mobil[index_target][4] = input("Masukkan status baru (Available/Not Available): ")
            else:
                print("Pilihan tidak valid.")
            
            table_update = PrettyTable()
            table_update.field_names = ["ID", "Type Mobil", "No. Plat", "Harga Sewa/Hari", "Status"]
            table_update.add_rows(data_mobil)
            table_update.add_autoindex("No")
            
            print("Data berhasil diupdate! ✅")
            print(f"Daftar Mobil Terbaru:\n", table_update)
        else:
            print("\nID tidak ditemukan ❌")

    #==============
    # MENU 4 - HAPUS MOBIL
    #==============
    elif menu == 4:
        table = PrettyTable()
        table.field_names = ["ID", "Type Mobil", "No. Plat", "Harga Sewa/Hari", "Status"]
        table.add_rows(data_mobil)
        table.add_autoindex("No")
        print(f"Daftar Mobil\n", table)

        cari_id = input("Masukkan ID Mobil yang ingin dihapus: ").upper()

        index_target = -1
        for i in range(len(data_mobil)):
            if data_mobil[i][0] == cari_id:
                index_target = i
                break

        if index_target != -1:
            print(f"\nData ditemukan: {data_mobil[index_target][1]}\n")
            
            konfirmasi = input(f"Yakin ingin menghapus {data_mobil[index_target][1]}? (Ya/Tidak): ").lower()
            if konfirmasi == 'ya':
                del data_mobil[index_target]
                print("Data Berhasil Dihapus ✅")
            
            table_update = PrettyTable()
            table_update.field_names = ["ID", "Type Mobil", "No. Plat", "Harga Sewa/Hari", "Status"]
            table_update.add_rows(data_mobil)
            table_update.add_autoindex("No")
            
            print(f"\nDaftar Mobil Terbaru:\n", table_update)
        else:
            print("\nID tidak ditemukan ❌")

    #==============
    # MENU 5 - CARI MOBIL
    #==============
    elif menu == 5:
        while True:
            table = PrettyTable()
            table.field_names = ["ID", "Type Mobil", "No. Plat", "Harga Sewa/Hari", "Status"]
            table.add_rows(data_mobil)
            table.add_autoindex("No")
            print(f"Daftar Mobil\n", table)

            print("\n--- CARI MOBIL BERDASARKAN MERK ---\n")
            keyword = input("Masukkan merk mobil yang dicari: ").lower()
            hasil_cari = []

            for i in data_mobil:
                if keyword in i[1].lower():
                 hasil_cari.append(i)
        
            if not hasil_cari:
                print(f"\n❌ Tidak ada merk mobil '{keyword}' di dalam sistem kami.")
            else:
                print(f"\n✅ Menampilkan {len(hasil_cari)} data yang ditemukan:")

                table_hasil = PrettyTable()
                table_hasil.field_names = ["ID", "Type Mobil", "No. Plat", "Harga Sewa/Hari", "Status"]
                table_hasil.add_rows(hasil_cari)
                table_hasil.add_autoindex("No")
                print(table_hasil)

                # PILIHAN SETELAH CARI
                print("""
            =========== PILIHAN LANJUTAN ===========
                        1. Lanjut Checkout
                        2. Cari Ulang
                        3. Kembali ke Menu Utama
                    """)
                
                opsi = int(input("Pilih (1/2/3): "))

                # LGSG LANJUT CHECKOUT
                if opsi == 1:
                    id_sewa = input("\nMasukkan ID Mobil yang ingin disewa: ").upper()

                    #Cari Mobil berdasarkan ID yang diinput
                    found = False
                    for m in data_mobil:
                        if m[0] == id_sewa:
                            found = True
                            if m[4] == 'Available':
                                #Proses Checkout
                                lama_sewa = int(input("Mobil AVAILABLE, masukkan total jangka waktu penyewaan (hari): "))
                                harga = m[3]
                                total_sewa = harga * lama_sewa

                                print(f"\n--- RINGKASAN PEMESANAN ---\n")
                                print(f"Type Mobil  : {m[1]}")
                                print(f"Lama Sewa   : {lama_sewa} hari")
                                print(f"Total Harga : Rp{total_sewa}")
                                print("-------------------------------")
                                konfirmasi = input("\nLanjutkan Pembayaran? (Ya/Tidak): ").lower()

                                if konfirmasi == 'ya':
                                    m[4] = 'Not Available'
                                    print("✅ Pemesanan BERHASIL, silahkan lanjutkan ke proses pembayaran di loket.")
                                else:
                                    print("❌ Pemesanan DIBATALKAN.")
                            else:
                                print("\n⚠️ Maaf, mobil ini sedang tidak tersedia (Not Available).")
                            break

                    if not found:
                        print("❌ ID Mobil tidak ditemukan.")
                    break
                elif opsi == 2:
                    print("🔄 Mengulang pencarian...")
                    continue
                elif opsi == 3:
                    print("Kembali ke Menu Utama")
                    break
                else:
                    print("⚠️ Pilihan tidak valid.")

    #==============
    # MENU 6 - SEWA MOBIL
    #==============
    elif menu == 6:
        table = PrettyTable()
        table.field_names = ["ID", "Type Mobil", "No. Plat", "Harga Sewa/Hari", "Status"]
        table.add_rows(data_mobil)
        table.add_autoindex("No")
        print(f"Daftar Mobil\n", table)

        id_sewa = input("\nMasukkan ID Mobil yang ingin disewa: ").upper()

        #Cari Mobil berdasarkan ID yang diinput
        found = False
        for m in data_mobil:
            if m[0] == id_sewa:
                found = True
                if m[4] == 'Available':
                #Proses Checkout
                    lama_sewa = int(input("Mobil AVAILABLE, masukkan total jangka waktu penyewaan (hari): "))
                    harga = m[3]
                    total_sewa = harga * lama_sewa

                    print(f"\n--- RINGKASAN PEMESANAN ---\n")
                    print(f"Type Mobil  : {m[1]}")
                    print(f"Lama Sewa   : {lama_sewa} hari")
                    print(f"Total Harga : Rp{total_sewa}")
                    print("-------------------------------")
                    konfirmasi = input("\nLanjutkan Pembayaran? (Ya/Tidak): ").lower()

                    if konfirmasi == 'ya':
                        m[4] = 'Not Available'
                        print("✅ Pemesanan BERHASIL, silahkan lanjutkan ke proses pembayaran di loket.")
                    else:
                        print("❌ Pemesanan DIBATALKAN.")
                else:
                    print("\n⚠️ Maaf, mobil ini sedang tidak tersedia (Not Available).")
                break
        if not found:
            print("❌ ID Mobil tidak ditemukan.")

    #==============
    # MENU 7 - EXIT MENU
    #==============
    elif menu == 7:
        print("\nTERIMA KASIH, HATI-HATI DI JALAN")
        break
    
    else:
        print("❌ Menu tidak tersedia ❌")









    


                

                            


              

           




    