# Kontak App

Aplikasi manajemen kontak berbasis Python dengan antarmuka CLI dan penyimpanan lokal JSON Lines (JSONL). Proyek ini menunjukkan pemisahan tanggung jawab antara antarmuka, model data, validasi, dan lapisan penyimpanan.

## Fitur

- **Tambah kontak** dengan ID otomatis berformat `KNTK-0001`.
- **Tampilkan semua kontak** yang tersimpan.
- **Cari kontak** berdasarkan ID atau nama.
- **Ubah kontak** berdasarkan ID, dengan validasi data dan pemeriksaan nama duplikat.
- **Hapus kontak** dengan konfirmasi sebelum penghapusan.
- Validasi nomor telepon Indonesia menggunakan [`phonenumbers`](https://pypi.org/project/phonenumbers/).
- Penyimpanan satu kontak per baris dalam format JSONL.
- Penanganan error dengan exception dan kode error khusus.

## Teknologi

- Python 3.10+
- `phonenumbers`
- JSON Lines (JSONL)

## Persiapan

Clone repository, lalu buat dan aktifkan virtual environment:

```bash
git clone https://github.com/ariDsuseta/Kontak-app.git
cd Kontak-app
python -m venv .venv
```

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

## Menjalankan aplikasi

```bash
python main.py
```

> **Catatan:** Pada kondisi source saat ini, import `ui` dapat gagal karena `ui/__init__.py` mengimpor `KontakStorage` dari `ui_cli`, sedangkan kelas di modul tersebut bernama `KontakCLI`. Perbaiki import package tersebut sebelum menjalankan aplikasi.

Saat berjalan, aplikasi menampilkan menu untuk menambah, menampilkan, mencari, mengubah, dan menghapus kontak. Pilih menu `6` untuk keluar.

## Data kontak

Entry point `main.py` menggunakan file `data/My_kontak.jsonl`. Sementara itu, `KontakStorage()` tanpa argumen menggunakan `data/kontak.jsonl`. Kedua file menggunakan format JSONL: satu objek JSON pada setiap baris.

```json
{"id_kontak":"KNTK-0001","nama":"Budi Santoso","nomor_telepon":"081234567891","email":"budi@example.com"}
```

## Dokumentasi

Lihat **[Panduan penggunaan](docs/README.md)** untuk detail menu CLI, validasi, pencarian, pembaruan, penghapusan, dan penggunaan storage dari Python.

## Struktur proyek

```text
kontak_app/
├── data/                 # File data JSONL
├── docs/                 # Dokumentasi penggunaan
├── exception/            # Exception dan kode error
├── helper/               # Helper validasi nomor telepon
├── models/               # Model Kontak
├── storage/              # Baca/tulis dan kelola data JSONL
├── ui/                   # Antarmuka CLI
├── main.py               # Entry point aplikasi
└── README.md
```

## Batasan

- Data disimpan secara lokal dalam file; belum menggunakan database.
- Nomor telepon divalidasi dengan region default Indonesia (`ID`).
- Email bersifat opsional dan belum divalidasi formatnya.
