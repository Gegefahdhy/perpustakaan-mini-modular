from admin import menu_admin
from auth import daftar_akun, login_page
from pembaca import menu_pembaca
from storage import muat_akun, muat_katalog, muat_peminjaman


def main():
    katalog = muat_katalog()
    daftar_pinjam = muat_peminjaman()
    daftar_akun_list = muat_akun()

    while True:
        print("\n=== PERPUSTAKAAN MINI (SDGs 4: LITERASI UNTUK SEMUA) ===")
        print("1. Login (Admin / Pembaca)")
        print("2. Daftar Akun Pembaca")
        print("3. Keluar")

        pilihan = input("Pilih menu (1-3): ").strip()

        if pilihan == "1":
            akun_aktif = login_page(daftar_akun_list)
            if akun_aktif:
                if akun_aktif.get("role") == "admin":
                    menu_admin(katalog, daftar_pinjam, akun_aktif)
                else:
                    menu_pembaca(katalog, daftar_pinjam, akun_aktif)
        elif pilihan == "2":
            daftar_akun(daftar_akun_list)
        elif pilihan == "3":
            print("Terima kasih telah menggunakan sistem perpustakaan mini!")
            break
        else:
            print("Pilihan tidak valid, silakan coba lagi.")


if __name__ == "__main__":
    main()