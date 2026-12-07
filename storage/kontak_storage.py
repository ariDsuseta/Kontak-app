import json
from pathlib import Path

from exception import (
    ErrCodec,
    ErrorCode,
    ErrOs,
    ErrPermision,
    ErrValue,
    ValidationError,
)
from models import Kontak


class KontakStorage:
    """Menyimpan dan mengelola data kontak dalam format file JSONL."""

    def __init__(self, file_path: str = "data/kontak.jsonl") -> None:
        """Menyiapkan path file dan membuat folder induk jika belum ada."""
        self.file_path = Path(file_path)
        # buat folder otomatis jika belum ada
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        self._sinkronkan_counter()

    def cari_kontak(self, kata_kunci: str) -> Kontak | None:
        """Mencari data kontak berdasarkan ID atau Nama di dalam file JSONL dan mengembalikannya sebagai objek Kontak."""
        if not self.file_path.exists():
            return None

        kata_kunci_bersih = kata_kunci.strip().lower()

        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                for baris in file:
                    if not baris.strip():
                        continue
                    data = json.loads(baris)

                    id_cocok = (
                        data.get("id_kontak").strip().lower() == kata_kunci_bersih
                    )
                    nama_cocok = kata_kunci_bersih in str(data.get("nama", "")).lower()
                    if id_cocok or nama_cocok:
                        return Kontak.from_dict(data)

            return None

        except UnicodeDecodeError as e:
            byte_code = hex(e.object[e.start])
            err = ErrorCode.UNICODE_ERR
            raise ErrCodec(
                msg=err.format_msg(
                    codec=e.encoding, byte=byte_code, position=e.start, reason=e.reason
                ),
                code=err.code,
            )

    # method pembantu
    def _validasi_by_nama(self, nama: str) -> bool:
        if not self.file_path.exists():
            return False

        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                for baris in file:
                    if not baris.strip():
                        continue
                    data = json.loads(baris)
                    data_bersih = data.get("nama").strip().lower()
                    nama_bersih = nama.strip().lower()
                    if data_bersih == nama_bersih:
                        return True
            return False

        except UnicodeDecodeError as e:
            byte_code = hex(e.object[e.start])
            err = ErrorCode.UNICODE_ERR
            raise ErrCodec(
                msg=err.format_msg(
                    codec=e.encoding, byte=byte_code, position=e.start, reason=e.reason
                ),
                code=err.code,
            )

    def _sinkronkan_counter(self) -> None:
        if not self.file_path.exists():
            return
        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                id_kontak = []
                for baris in file:
                    if not baris.strip():
                        continue

                    data_id = json.loads(baris.strip()).get("id_kontak")
                    if data_id and "-" in data_id:
                        id_kontak.append(int(data_id.split("-")[1]))
                if id_kontak:
                    Kontak.set_counter(max(id_kontak))

        except UnicodeDecodeError as e:
            byte_code = hex(e.object[e.start])
            err = ErrorCode.UNICODE_ERR
            raise ErrCodec(
                msg=err.format_msg(
                    codec=e.encoding, byte=byte_code, position=e.start, reason=e.reason
                ),
                code=err.code,
            )

    def tambah(self, kontak: Kontak) -> None:
        """Mengonversi objek kontak ke format JSON dan menambahkannya ke baris baru dalam file penyimpanan."""
        # validasi nama jika ada gagalkan penyimpanan

        if self._validasi_by_nama(kontak.nama):
            err = ErrorCode.DUPLICATE_DATA
            raise ValidationError(msg=err.format_msg(field=kontak.nama), code=err.code)

        try:
            baris_json = json.dumps(kontak.to_dict(), ensure_ascii=False)
        except (TypeError, ValueError) as e:
            err = ErrorCode.ERR_VALUE
            raise ErrValue(
                msg=err.format_msg(field="Kontak", err=e), code=err.code
            ) from e

        try:
            with open(self.file_path, "a", encoding="utf-8") as file:
                file.write(baris_json + "\n")
        except PermissionError:
            err = ErrorCode.ERR_PERMISION
            raise ErrPermision(
                msg=err.format_msg(file_path=self.file_path, code=err.code)
            )
        except OSError as e:
            err = ErrorCode.ERR_OS
            raise ErrOs(msg=err.format_msg(err=e), code=err.code) from e


# except FileNotFoundError:
#     print(f"[ERR_FILE_NOT_FOUND] File {self.file_path} tidak di temukan")
# except PermissionError:
#     print(f"[ERR_PERMISSION] Pastiakn {self.file_path} sedang tidak di buka")
# except IsADirectoryError:
#     print(f"[ERR_DIRECTORY] '{self.file_path}' adalah sebuah folder bukan file")
# except UnicodeError:
#     print("[ERR_UNICODE] Format karakter file tidak terbaca (bukan UTF-8).")
# except OSError as e:
#     print(f"[ERR_OS] Error sistem saat membuka file: {e}")
