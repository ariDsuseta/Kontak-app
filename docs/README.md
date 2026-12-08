# Panduan Penggunaan Kontak App

Dokumen ini menjelaskan persiapan, menu CLI, dan API penyimpanan Kontak App.

## Persyaratan dan instalasi

- Python 3.10 atau lebih baru
- Paket `phonenumbers`

Buat virtual environment dari root proyek dan pasang dependensi:

```bash
python -m venv .venv

# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1

python -m pip install phonenumbers
```

Jalankan aplikasi dengan:

```bash
python main.py
```

> **Catatan import:** Pada source saat ini, `ui/__init__.py` mengimpor `KontakStorage` dari `ui_cli.py`, padahal kelas antarmukanya bernama `KontakCLI`. Import package tersebut perlu diperbaiki sebelum perintah di atas dapat dijalankan.

## Menu CLI

Setelah aplikasi berhasil dijalankan, gunakan pilihan menu berikut:

| Pilihan | Operasi | Penggunaan |
| --- | --- | --- |
| `1` | Tambah kontak | Isi nama, nomor telepon, dan email opsional. |
| `2` | Tampilkan semua | Menampilkan seluruh kontak yang tersimpan. |
| `3` | Cari kontak | Cari berdasarkan ID atau nama. |
| `4` | Ubah kontak | Masukkan ID, lalu isi hanya nilai yang ingin diubah. Tekan Enter untuk mempertahankan nilai saat ini. |
| `5` | Hapus kontak | Masukkan ID dan konfirmasikan dengan `y`; pilihan lain membatalkan penghapusan. |
| `6` | Keluar | Mengakhiri aplikasi. |

Setelah setiap operasi, tekan Enter untuk kembali ke menu.

## Validasi kontak

- Nama wajib berupa teks dan tidak boleh kosong.
- Nomor telepon wajib berupa nomor yang valid menurut `phonenumbers` dengan region default `ID`.
- Email opsional. Email disimpan sebagai teks dan formatnya tidak divalidasi.
- Nama kontak harus unik; pemeriksaan duplikasi mengabaikan kapitalisasi dan spasi di awal/akhir.
- Saat mengubah kontak, masukkan ID kontak yang tepat. Nama yang dipakai kontak lain akan ditolak.

## Lokasi dan format data

Entry point `main.py` membuat `KontakStorage("data/My_kontak.jsonl")`. Pemakaian `KontakStorage()` tanpa argumen menggunakan `data/kontak.jsonl`.

Data ditulis sebagai JSON Lines (JSONL), yaitu satu objek JSON per baris:

```json
{"id_kontak":"KNTK-0001","nama":"Budi Santoso","nomor_telepon":"081234567891","email":"budi@example.com"}
```

ID dibuat otomatis dengan awalan `KNTK-`. Storage menyelaraskan counter dari ID yang ada di file saat diinisialisasi.

## Menggunakan storage dari Python

Contoh berikut menggunakan file terpisah agar data utama tidak terpengaruh:

```python
from exception import NotFoundErr, ValidationError
from models import Kontak
from storage import KontakStorage

storage = KontakStorage(file_path="data/kontak-demo.jsonl")

# Tambah
kontak = Kontak(
    nama="Budi Santoso",
    nomor_telepon="081234567891",
    email="budi@example.com",
)
try:
    storage.tambah(kontak)
except ValidationError as error:
    print(f"Kontak tidak dapat ditambahkan: {error}")

# Cari berdasarkan ID atau nama
hasil = storage.cari_kontak("Budi")
if hasil is not None:
    print(hasil.to_dict())

# Tampilkan semua
for item in storage.ambil_semua():
    print(item.to_dict())

# Hapus berdasarkan ID
try:
    storage.hapus_kontak("KNTK-0001")
except NotFoundErr as error:
    print(f"Kontak tidak ditemukan: {error}")
```

### Memperbarui kontak

Ambil objek berdasarkan ID, ubah properti yang diperlukan, lalu simpan melalui `update_kontak()`. Setter model tetap memvalidasi nama dan nomor telepon.

```python
kontak = storage.cari_kontak("KNTK-0001")

if kontak is not None:
    kontak.nama = "Budi Santoso Putra"
    kontak.nomor_telepon = "081234567892"

    try:
        storage.update_kontak(kontak)
    except ValidationError as error:
        print(f"Kontak tidak dapat diperbarui: {error}")
```

Metode update mengidentifikasi record melalui `id_kontak`. Bila ID tidak ada, storage mengangkat `NotFoundErr`. Bila nama baru sudah digunakan oleh kontak lain, storage mengangkat `ValidationError`.

## Operasi storage

| Metode | Hasil |
| --- | --- |
| `tambah(kontak)` | Menyimpan kontak baru; menolak nama duplikat. |
| `cari_kontak(kata_kunci)` | Mengembalikan kontak pertama yang cocok dengan ID atau sebagian nama, atau `None`. |
| `ambil_semua()` | Mengembalikan daftar objek `Kontak`. |
| `update_kontak(kontak_baru)` | Memperbarui kontak yang memiliki ID sama. |
| `hapus_kontak(id_kontak)` | Menghapus kontak dengan ID yang cocok persis. |

## Error umum

- `ValidationError`: input tidak valid atau nama duplikat.
- `NotFoundErr`: kontak atau file data yang diperlukan tidak ditemukan.
- `ErrCodec`: file tidak dapat dibaca sebagai UTF-8.
- `ErrPermision` dan `ErrOs`: masalah izin akses atau operasi sistem pada file.

Exception dan kode error dapat diimpor dari package `exception`.
