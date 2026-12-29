from datetime import datetime
daftar_jadwal = []
while True :
    print ('==========Sistem Pengelolaan Jadwal==========\n')
    print ('1.tambah jadwal\n2.lihat jadwal\n3.cari jadwal dari tanggal\n4.lihat laporan jumlah jadwal\n5.keluar\n')
    try :
        pilihan = int(input('masukkan pilihan menu 1-5 : '))
    except ValueError :
        print("input tidak valid!\n")
        continue
    match pilihan :
        case 1 :
            jadwal = {}
            jadwal['nama kegiatan'] = input('masukkan nama kegiatan : ')
            jadwal['tanggal'] = input('masukkan tanggal (DD-MM-YYYY) : ')
            try :
                tanggal_valid = datetime.strptime(jadwal['tanggal'], '%d-%m-%Y')
            except ValueError :
                print ('format tanggal salah\n')
                continue
            jadwal['waktu'] = input('masukkan waktu (HH:MM) : ')
            try :
                waktu_valid = datetime.strptime(jadwal['waktu'], '%H:%M')
            except ValueError :
                print ('input tidak benar!\n')
                continue
            konfirmasi = input('apakah yakin jadwal ini mau ditambahkan? (y/n) : ')
            match konfirmasi.lower() :
                case 'y' :
                    daftar_jadwal.append(jadwal)
                    print ('jadwal telah ditambahkan\n')
                case 'n' :
                    print ('jadwal tidak ditambahkan\n')
                case _ :
                    print ('input tidak valid!\n')
        case 2 :
            if not daftar_jadwal :
                print('saat ini belum ada jadwal yang ditambahkan!\n')
                continue
            else :
                for i, jadwal in enumerate (daftar_jadwal,1) :
                    print (f'jadwal ke-{i}')
                    print (f'nama kegiatan  : {jadwal['nama kegiatan']}')
                    print (f'tanggal    : {jadwal['tanggal']}')
                    print (f'waktu  : {jadwal['waktu']}\n')
        case 3 :
            if not daftar_jadwal :
                print('saat ini belum ada jadwal yang ditambahkan!\n')
                continue
            else :
                cari = input('masukkan tanggal yang mau dicari (DD-MM-YYYY) : ')
                try :
                    cari_valid = datetime.strptime(cari, '%d-%m-%Y')
                except ValueError :
                    print ('format tidak sesuai!\n')
                    continue
                for jadwal in daftar_jadwal :
                    if cari == jadwal['tanggal'] :
                        print (f'nama kegiatan  : {jadwal['nama kegiatan']}')
                        print (f'tanggal        : {jadwal['tanggal']}')
                        print (f'waktu          : {jadwal['waktu']}\n')
                        break
                else :
                    print ('jadwal tidak ditemukan!\n')
                    continue
        case 4 :
            if not daftar_jadwal :
                print('saat ini belum ada jadwal yang ditambahkan!\n')
                continue
            else :
                jumlah = len(daftar_jadwal)
                print (f'jumlah laporan jadwal yang tersimpan saat ini adalah : {jumlah}\n')
                continue
                    
        case 5 :
            pengguna = input('apakah mau keluar? (y/n) : ')
            if pengguna.lower() == "y" :
                print ('baiklah')
                break
            elif pengguna.lower() == 'n' :
                continue
            else :
                print('input tidak valid!\n')
                continue
        case _ :
            print ('input tidak valid!\n')
            continue