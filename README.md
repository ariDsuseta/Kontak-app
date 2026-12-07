# Kontak App

Aplikasi pengelolaan kontak sederhana berbasis Python. Proyek ini mendemonstrasikan pemodelan data, validasi input, penanganan error khusus, dan penyimpanan persisten menggunakan format JSON Lines (JSONL).

## Fitur

- Membuat objek kontak dengan ID otomatis berformat `KNTK-0001`.
- Memvalidasi nama dan nomor telepon sebelum kontak disimpan.
- Memeriksa nomor telepon Indonesia menggunakan pustaka `phonenumbers`.
- Mencegah penyimpanan nama kontak duplikat (pencocokan tanpa membedakan huruf besar/kecil).
- Menyimpan kontak sebagai satu objek JSON per baris di `data/kontak.jsonl`.
- Mencari kontak berdasarkan ID atau sebagian nama.
- Menggunakan exception khusus dan kode error untuk melaporkan kegagalan validasi maupun penyimpanan.

## Teknologi

- Python 3.10 atau lebih baru
- [`phonenumbers`](https://pypi.org/project/phonenumbers/)
- JSON Lines (JSONL) untuk penyimpanan lokal

## Memulai

Pastikan Python 3.10+ dan `pip` sudah terpasang. Dari direktori utama proyek, buat virtual environment dan pasang dependensi:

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

Pasang pustaka yang diperlukan:

```bash
python -m pip install phonenumbers
```

Jalankan contoh program:

```bash
python main.py
```

`main.py` berisi contoh penyimpanan satu kontak bernama `Jhon Lodong`. Karena nama tersebut sudah ada dalam data contoh, menjalankan program pada kondisi awal akan menampilkan pesan kontak duplikat. Perilaku ini menunjukkan validasi duplikasi yang diterapkan oleh penyimpanan.

## Menggunakan sebagai modul

Kelas model dan penyimpanan dapat digunakan dari kode Python lain:

```python
from exception import ValidationError
from models import Kontak
from storage import KontakStorage

storage = KontakStorage()
kontak = Kontak(
    nama="Budi Santoso",
    nomor_telepon="+6281234567890",
    email="budi@example.com",
)

try:
    storage.tambah(kontak)
except ValidationError as error:
    print(f"Kontak tidak dapat disimpan: {error}")
else:
    hasil = storage.cari_kontak("Budi")
    if hasil:
        print(hasil.to_dict())
```

Penyimpanan secara default menggunakan `data/kontak.jsonl`. Path lain dapat diberikan saat membuat storage:

```python
storage = KontakStorage(file_path="data/kontak-dev.jsonl")
```

## Struktur proyek

```text
kontak_app/
├── data/
│   └── kontak.jsonl          # Data kontak dalam format JSONL
├── exception/
│   ├── err_code.py           # Kode error dan template pesan
│   └── exceptions.py         # Exception khusus aplikasi
├── helper/
│   └── helpers.py            # Validasi nomor telepon
├── models/
│   └── kontak.py             # Model Kontak dan konversi dictionary
├── storage/
│   └── kontak_storage.py     # Penyimpanan dan pencarian JSONL
└── main.py                   # Contoh penggunaan
```

## Format data

Setiap baris dalam `data/kontak.jsonl` menyimpan satu kontak:

```json
{"id_kontak":"KNTK-0001","nama":"Jhon Doe","nomor_telepon":"081234567891","email":""}
```

## Catatan

- Program saat ini menyediakan model, penyimpanan, dan contoh penggunaan; `main.py` bukan antarmuka CLI interaktif.
- Operasi yang tersedia pada storage adalah menambah dan mencari kontak. Fitur mengubah atau menghapus kontak belum tersedia.
- Nomor telepon diperiksa menggunakan aturan pustaka `phonenumbers` dengan wilayah default Indonesia (`ID`).
- Email disimpan sebagai teks; format alamat email belum divalidasi.
