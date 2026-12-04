# Perpustakaan Mini Modular (SDGs 4)

Aplikasi perpustakaan mini berbasis Python dengan arsitektur modular yang mendukung **SDG 4 (Pendidikan Berkualitas)** melalui pengelolaan akses bacaan, peminjaman dan pengembalian buku, serta manajemen data perpustakaan yang terstruktur.

## Struktur Projek

* `main.py` — *Entry point* utama aplikasi dan alur menu awal.
* `auth.py` — Registrasi akun, login, dan *hashing* password menggunakan SHA-256.
* `admin.py` — Fitur admin untuk menambah buku, menambah stok, menghapus buku, dan menu admin.
* `pembaca.py` — Katalog buku, peminjaman, pengembalian, dan menu pembaca.
* `storage.py` — Konstanta serta fungsi muat dan simpan data berbasis JSON.
* `.gitignore` — Daftar file/folder yang dikecualikan dari pelacakan Git.

## Cara Menjalankan Projek

1. Pastikan **Python 3** sudah terinstal di komputer Anda.
2. *Clone* repositori ini:
   ```bash
   git clone [https://github.com/Gegefahdhy/perpustakaan-mini-modular.git](https://github.com/Gegefahdhy/perpustakaan-mini-modular.git)
   cd perpustakaan-mini-modular
