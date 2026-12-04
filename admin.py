from pembaca import tampilkan_katalog
from storage import simpan_katalog


def tambah_buku(katalog):
    print("\n--- TAMBAH BUKU BARU ---")
    kode = input("Masukkan Kode Buku (contoh: B004): ").strip().upper()
    if not kode:
        print("[ERROR] Kode buku tidak boleh kosong.")
        return

    for buku in katalog:
        if buku["kode"].upper() == kode:
            print(f"[ERROR] Kode buku '{kode}' sudah terdaftar.")
            return

    judul = input("Masukkan Judul Buku: ").strip()
    if not judul:
        print("[ERROR] Judul buku tidak boleh kosong.")
        return

    penulis = input("Masukkan Nama Penulis: ").strip()
    if not penulis:
        print("[ERROR] Nama penulis tidak boleh kosong.")
        return

    try:
        stok = int(input("Masukkan Jumlah Stok Awal: ").strip())
        if stok < 0:
            print("[ERROR] Stok awal tidak boleh negatif.")
            return
    except ValueError:
        print("[ERROR] Stok harus berupa angka bulat.")
        return

    buku_baru = {
        "kode": kode,
        "judul": judul,
        "penulis": penulis,
        "stok": stok,
    }
    katalog.append(buku_baru)
    simpan_katalog(katalog)
    print(f"[BERHASIL] Buku '{judul}' ({kode}) dengan stok {stok} berhasil ditambahkan.")


def tambah_stok(katalog):
    tampilkan_katalog(katalog)
    kode_cari = input("Masukkan Kode Buku yang ingin ditambah stoknya: ").strip().upper()

    for buku in katalog:
        if buku["kode"].upper() == kode_cari:
            try:
                jumlah_tambah = int(input("Masukkan Jumlah Stok Tambahan: ").strip())
                if jumlah_tambah <= 0:
                    print("[ERROR] Jumlah tambahan harus lebih dari 0.")
                    return
            except ValueError:
                print("[ERROR] Jumlah tambahan harus berupa angka bulat.")
                return

            buku["stok"] += jumlah_tambah
            simpan_katalog(katalog)
            print(
                f"[BERHASIL] Stok '{buku['judul']}' ({buku['kode']}) bertambah {jumlah_tambah}. Total stok sekarang: {buku['stok']}."
            )
            return

    print("[ERROR] Kode buku tidak ditemukan.")


def hapus_buku(katalog, daftar_pinjam):
    tampilkan_katalog(katalog)
    kode_hapus = input("Masukkan Kode Buku yang ingin dihapus: ").strip().upper()

    for idx, buku in enumerate(katalog):
        if buku["kode"].upper() == kode_hapus:
            sedang_dipinjam = any(
                t.get("kode_buku") == buku["kode"] and t.get("status") == "Dipinjam"
                for t in daftar_pinjam
            )
            if sedang_dipinjam:
                print(
                    f"[GAGAL] Buku '{buku['judul']}' ({buku['kode']}) masih berstatus Dipinjam, tidak bisa dihapus."
                )
                return

            konfirmasi = input(
                f"Yakin ingin menghapus buku '{buku['judul']}' ({buku['kode']})? (y/n): "
            ).strip().lower()
            if konfirmasi == "y":
                buku_terhapus = katalog.pop(idx)
                simpan_katalog(katalog)
                print(
                    f"[BERHASIL] Buku '{buku_terhapus['judul']}' ({buku_terhapus['kode']}) telah dihapus."
                )
            else:
                print("[INFO] Penghapusan buku dibatalkan.")
            return

    print("[ERROR] Kode buku tidak ditemukan.")


def menu_admin(katalog, daftar_pinjam, akun_aktif):
    while True:
        print(f"\n=== MENU ADMIN - {akun_aktif.get('nama')} ===")
        print("1. Lihat Katalog Buku")
        print("2. Tambah Buku Baru")
        print("3. Tambah Stok Buku")
        print("4. Hapus Buku")
        print("5. Logout")

        pilihan = input("Pilih menu (1-5): ").strip()

        if pilihan == "1":
            tampilkan_katalog(katalog)
        elif pilihan == "2":
            tambah_buku(katalog)
        elif pilihan == "3":
            tambah_stok(katalog)
        elif pilihan == "4":
            hapus_buku(katalog, daftar_pinjam)
        elif pilihan == "5":
            print("[INFO] Anda telah logout dari halaman Admin.")
            break
        else:
            print("Pilihan tidak valid, silakan coba lagi.")