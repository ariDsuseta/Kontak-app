# Panduan Penggunaan Kontak App

Dokumen ini menjelaskan cara menggunakan model `Kontak` dan `KontakStorage` untuk mengelola data kontak.

## Persiapan

Pasang dependensi dari direktori utama proyek:

```bash
python -m pip install phonenumbers
```

Pastikan versi Python 3.10 atau lebih baru. Import API proyek dari root repository:

```python
from exception import NotFoundErr, ValidationError
from models import Kontak
from storage import KontakStorage
```

Inisialisasikan storage sebelum membuat kontak. Secara default, storage menggunakan `data/kontak.jsonl` dan menyelaraskan penghitung ID dengan data yang sudah tersimpan.

```python
storage = KontakStorage()
```

Untuk menggunakan berkas data terpisah, berikan path saat membuat storage:

```python
storage = KontakStorage(file_path="data/kontak-demo.jsonl")
```

## Membuat dan menambahkan kontak

Nama dan nomor telepon wajib diisi. Nomor diperiksa sebagai nomor Indonesia (`ID`) oleh `phonenumbers`. Email opsional; email tidak divalidasi formatnya.

```python
kontak = Kontak(
    nama="Budi Santoso",
    nomor_telepon="081234567891",
    email="budi@example.com",
)

try:
    storage.tambah(kontak)
except ValidationError as error:
    print(f"Kontak tidak dapat ditambahkan: {error}")
```

Jika ID tidak diberikan, ID akan dibuat dengan awalan `KNTK-`, misalnya `KNTK-0001`. Penyimpanan menolak nama yang sudah terdaftar tanpa membedakan kapitalisasi. ID hanya dibuat otomatis; jangan membuat objek kontak sebelum storage menyelaraskan penghitung dengan file data.

## Mencari kontak

`cari_kontak()` menerima ID atau kata kunci nama. Pencarian nama tidak membedakan kapitalisasi dan dapat mencocokkan sebagian nama. Metode mengembalikan objek `Kontak`, atau `None` jika tidak ada hasil.

```python
hasil = storage.cari_kontak("Budi")

if hasil is not None:
    print(hasil.to_dict())
else:
    print("Kontak tidak ditemukan")
```

## Menampilkan semua kontak

`ambil_semua()` mengembalikan daftar objek `Kontak`. Jika file belum ada atau belum berisi kontak, hasilnya berupa daftar kosong.

```python
for kontak in storage.ambil_semua():
    print(
        f"{kontak.id_kontak}: {kontak.nama} "
        f"| {kontak.nomor_telepon} | {kontak.email or '-'}"
    )
```

## Menghapus kontak

`hapus_kontak_by_id()` menghapus kontak yang ID-nya cocok persis. Metode tidak mengembalikan nilai. Jika file data atau kontak dengan ID tersebut tidak ditemukan, metode melempar `NotFoundErr`.

```python
try:
    storage.hapus_kontak_by_id("KNTK-0001")
except NotFoundErr as error:
    print(f"Kontak tidak dapat dihapus: {error}")
```

Pastikan ID yang digunakan benar sebelum menjalankan penghapusan. Untuk contoh yang aman, uji menggunakan file terpisah, misalnya `data/kontak-demo.jsonl`, bukan file data utama.

## Format file data

File menggunakan format JSON Lines: satu objek JSON pada setiap baris.

```json
{"id_kontak":"KNTK-0001","nama":"Budi Santoso","nomor_telepon":"081234567891","email":"budi@example.com"}
```

Simpan file sebagai UTF-8 dan jangan membungkus seluruh baris dalam array JSON.

## Error yang umum

- `ValidationError`: nama atau nomor tidak valid, atau nama sudah terdaftar.
- `NotFoundErr`: file data atau kontak dengan ID yang diminta tidak ditemukan.
- `ErrCodec`: file data tidak dapat dibaca sebagai UTF-8.
- `ErrPermision` / `ErrOs`: masalah izin atau operasi sistem saat membaca/menulis data.

Exception dapat diimpor dari package `exception`.
