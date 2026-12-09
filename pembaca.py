from datetime import datetime
from storage import (
    BATAS_MENIT,
    DENDA_PER_MENIT,
    FORMAT_WAKTU,
    simpan_katalog,
    simpan_peminjaman,
)


def tampilkan_katalog(katalog):
    print("\n" + "=" * 68)
    print(
        f"{'KODE':<8} | {'JUDUL BUKU':<28} | {'PENULIS':<18} | {'STOK':<4}"
    )
    print("=" * 68)
    for buku in katalog:
        print(
            f"{buku['kode']:<8} | {buku['judul']:<28} | {buku['penulis']:<18} | {buku['stok']:<4}"
        )
    print("=" * 68)


def pinjam_buku(katalog, daftar_pinjam, akun_aktif):
    tampilkan_katalog(katalog)
    kode_cari = input("Masukkan Kode Buku yang ingin dipinjam: ").strip().upper()

    for buku in katalog:
        if buku["kode"] == kode_cari:
            if buku["stok"] > 0:
                nama = akun_aktif.get("nama") or input("Masukkan Nama Peminjam: ").strip()
                if not nama:
                    print("[ERROR] Nama peminjam tidak boleh kosong.")
                    return

                buku["stok"] -= 1
                id_trx = f"TRX{len(daftar_pinjam) + 1:03d}"
                tanggal_pinjam = datetime.now().strftime(FORMAT_WAKTU)

                transaksi_baru = {
                    "id_trx": id_trx,
                    "kode_buku": buku["kode"],
                    "judul_buku": buku["judul"],
                    "username": akun_aktif.get("username"),
                    "peminjam": nama,
                    "tanggal_pinjam": tanggal_pinjam,
                    "tanggal_kembali": None,
                    "status": "Dipinjam",
                    "denda": 0,
                }

                daftar_pinjam.append(transaksi_baru)
                simpan_katalog(katalog)
                simpan_peminjaman(daftar_pinjam)

                print(
                    f"[BERHASIL] ID {id_trx}: Buku '{buku['judul']}' dipinjam oleh {nama} ({tanggal_pinjam})."
                )
                return
            else:
                print("[GAGAL] Maaf, stok buku ini sedang habis.")
                return

    print("[ERROR] Kode buku tidak ditemukan.")



def menu_pembaca(katalog, daftar_pinjam, akun_aktif):
    while True:
        print(f"\n=== MENU PEMBACA / PEMINJAM - {akun_aktif.get('nama')} ===")
        print("1. Lihat Katalog Buku")
        print("2. Pinjam Buku")
        print("3. Kembalikan Buku")
        print("4. Logout")

        pilihan = input("Pilih menu (1-4): ").strip()

        if pilihan == "1":
            tampilkan_katalog(katalog)
        elif pilihan == "2":
            pinjam_buku(katalog, daftar_pinjam, akun_aktif)
        elif pilihan == "3":
            kembalikan_buku(katalog, daftar_pinjam, akun_aktif)
        elif pilihan == "4":
            print("[INFO] Anda telah logout dari halaman Pembaca.")
            break
        else:
            print("Pilihan tidak valid, silakan coba lagi.")