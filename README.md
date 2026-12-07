# Kontak App

Aplikasi pengelolaan kontak sederhana berbasis Python. Proyek ini menyediakan model kontak tervalidasi dan penyimpanan lokal dalam format JSON Lines (JSONL).

## Fitur

- Membuat kontak dengan ID otomatis berformat `KNTK-0001`.
- Memvalidasi nama dan nomor telepon Indonesia menggunakan `phonenumbers`.
- Mencegah nama kontak duplikat tanpa membedakan huruf besar/kecil.
- Menambahkan kontak ke penyimpanan JSONL.
- Mencari kontak berdasarkan ID atau sebagian nama.
- Menampilkan seluruh kontak.
- Menghapus kontak berdasarkan ID.
- Menggunakan exception khusus untuk validasi, data yang tidak ditemukan, dan kegagalan penyimpanan.

## Teknologi

- Python 3.10+
- [`phonenumbers`](https://pypi.org/project/phonenumbers/)
- JSON Lines (JSONL)

## Instalasi

```bash
python -m venv .venv
```

Aktifkan virtual environment:

```bash
# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1
```

Pasang dependensi:

```bash
python -m pip install phonenumbers
```

## Penyimpanan data

Secara default, data disimpan di `data/kontak.jsonl`, satu kontak per baris. Folder dan file dibuat otomatis bila belum tersedia. Anda dapat memberikan path lain melalui `KontakStorage(file_path=...)`.

## Menjalankan

```bash
python main.py
```

**Perhatian:** `main.py` saat ini berisi contoh yang menghapus kontak dengan ID tetap (`KNTK-0003`) sebelum menampilkan daftar. Data contoh yang disertakan tidak memiliki ID tersebut, sehingga program dapat menghasilkan error kontak tidak ditemukan. Periksa atau ubah ID di `main.py` sebelum menjalankannya agar sesuai dengan data lokal Anda.

## Panduan penggunaan

Untuk contoh lengkap menambah, mencari, menampilkan, dan menghapus kontak, lihat **[Panduan penggunaan](docs/README.md)**.

## Struktur proyek

```text
kontak_app/
├── data/
│   └── kontak.jsonl
├── docs/
│   └── README.md             # Panduan penggunaan API
├── exception/                # Exception khusus dan kode error
├── helper/                   # Validasi nomor telepon
├── models/                   # Model Kontak
├── storage/                  # Operasi penyimpanan JSONL
├── main.py                   # Contoh penggunaan
└── README.md
```

## Batasan saat ini

- Aplikasi berupa modul Python; belum tersedia antarmuka CLI interaktif atau UI.
- Email disimpan sebagai teks dan formatnya belum divalidasi.
- Belum tersedia fitur untuk memperbarui kontak.
