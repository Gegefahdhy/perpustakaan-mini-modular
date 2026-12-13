import json
import os
from aut import hash_password

FILE_KATALOG = "katalog_perpus.json"
FILE_PINJAM = "riwayat_peminjaman.json"
FILE_AKUN = "akun_pengguna.json"
BATAS_MENIT = 1
DENDA_PER_MENIT = 1000
FORMAT_WAKTU = "%Y-%m-%d %H:%M:%S"


def muat_katalog():
    if not os.path.exists(FILE_KATALOG):
        data_awal = [
            {
                "kode": "B001",
                "judul": "Filosofi Teras",
                "penulis": "Henry Manampiring",
                "stok": 3,
            },
            {
                "kode": "B002",
                "judul": "Clean Code",
                "penulis": "Robert C. Martin",
                "stok": 2,
            },
            {
                "kode": "B003",
                "judul": "Algoritma & Pemrograman",
                "penulis": "Rinaldi Munir",
                "stok": 4,
            },
        ]
        simpan_katalog(data_awal)
        return data_awal

    with open(FILE_KATALOG, "r", encoding="utf-8") as file:
        return json.load(file)


def simpan_katalog(data):
    with open(FILE_KATALOG, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

#riwayat peminjaman
def muat_peminjaman():
    if not os.path.exists(FILE_PINJAM):
        simpan_peminjaman([])
        return []
    with open(FILE_PINJAM, "r", encoding="utf-8") as file:
        return json.load(file)


def simpan_peminjaman(data):
    with open(FILE_PINJAM, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def muat_akun():
    akun_admin_default = {
        "username": "admin",
        "password": hash_password("admin123"),
        "nama": "Administrator",
        "role": "admin",
    }

    if not os.path.exists(FILE_AKUN):
        data_awal = [akun_admin_default]
        simpan_akun(data_awal)
        return data_awal

    with open(FILE_AKUN, "r", encoding="utf-8") as file:
        data_akun = json.load(file)

    #mengiterasi akun
    ada_admin = any(akun.get("role") == "admin" for akun in data_akun)
    if not ada_admin:
        data_akun.insert(0, akun_admin_default)
        simpan_akun(data_akun)

    return data_akun


def simpan_akun(data):
    with open(FILE_AKUN, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)