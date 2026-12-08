import json
import os
from collections.abc import Callable
from pathlib import Path

from exception import (
    ErrCodec,
    ErrorCode,
    ErrOs,
    ErrPermision,
    ErrValue,
    NotFoundErr,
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
        # jika file ukuran nya 0 byte
        if os.path.getsize(self.file_path) == 0:
            err = ErrorCode.IS_FILE_NOT_FOUND
            raise NotFoundErr(msg=err.format_msg(field="Kontak"), code=err.code)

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
            ) from e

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
            ) from e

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
            ) from e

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

    def ambil_semua(self) -> list[Kontak]:
        """Membaca semua baris JSONL menjadi list objek kontak"""
        if not self.file_path.exists():
            return []

        daftar_kontak = []
        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                for baris in file:
                    if baris.strip():
                        data = json.loads(baris)
                        daftar_kontak.append(Kontak.from_dict(data))
            return daftar_kontak
        except UnicodeDecodeError as e:
            byte_code = hex(e.object[e.start])
            err = ErrorCode.UNICODE_ERR
            raise ErrCodec(
                msg=err.format_msg(
                    codec=e.encoding, byte=byte_code, position=e.start, reason=e.reason
                ),
                code=err.code,
            ) from e

    def _tulis_ulang_stream(
        self, id_kontak: str, pengolah_baris: Callable[[dict], str | None]
    ) -> None:
        """Method internal untuk memodifikasi atau menghapus baris secara aman via file sementara."""

        if not self.file_path.exists():
            err = ErrorCode.FILE_NOT_FOUND
            raise NotFoundErr(msg=err.format_msg(field="Kontak"), code=err.code)

        # path file sementara
        temp_path = self.file_path.with_suffix(".jsonl.tmp")
        ditemukan = False

        try:
            with (
                open(self.file_path, "r", encoding="utf-8") as file_asli,
                open(temp_path, "w", encoding="utf-8") as file_sementara,
            ):
                for baris in file_asli:
                    if not baris.strip():
                        continue

                    data_json = json.loads(baris)
                    # Jika ID cocok, tandai ditemukan dan LEWATI (jangan ditulis ke file sementara)
                    if data_json.get("id_kontak") == id_kontak.strip():
                        ditemukan = True
                        hasil_baris = pengolah_baris(data_json)
                        # Jika hasil_baris bukan None (mode update), tulis baris baru.
                        # Jika None (mode hapus), otomatis dilewati.
                        if hasil_baris is not None:
                            file_sementara.write(hasil_baris)

                    else:
                        # Jika ID tidak cocok, salin baris asli ke file sementara
                        file_sementara.write(baris)

                if not ditemukan:
                    temp_path.unlink(missing_ok=True)
                    err = ErrorCode.NOT_FOUND
                    raise NotFoundErr(
                        msg=err.format_msg(field=f"ID {id_kontak}"), code=err.code
                    )
                # jika di temukan timpa file asli dengan file sementara secara atomik
                temp_path.replace(self.file_path)
        except UnicodeDecodeError as e:
            temp_path.unlink(missing_ok=True)
            byte_code = hex(e.object[e.start])
            err = ErrorCode.UNICODE_ERR
            raise ErrCodec(
                msg=err.format_msg(
                    codec=e.encoding, byte=byte_code, position=e.start, reason=e.reason
                ),
                code=err.code,
            ) from e
        except PermissionError:
            temp_path.unlink(missing_ok=True)
            err = ErrorCode.ERR_PERMISION
            raise ErrPermision(
                msg=err.format_msg(file_path=self.file_path), code=err.code
            )
        except OSError as e:
            temp_path.unlink(missing_ok=True)
            err = ErrorCode.ERR_OS
            raise ErrPermision(msg=err.format_msg(err=e), code=err.code)

    def _is_nama_terpakai(self, nama: str, id_kecuali: str) -> bool:
        nama_target = nama.strip().lower()

        with open(self.file_path, "r", encoding="utf-8") as file:
            for baris in file:
                if not baris.strip():
                    continue

                data_json = json.loads(baris)

                if (
                    data_json.get("id_kontak") != id_kecuali
                    and str(data_json.get("nama", "")).strip().lower() == nama_target
                ):
                    return True
            return False

    def hapus_kontak(self, id_kontak: str) -> None:
        """Mengahpus data kontak berdasrkan ID"""
        self._tulis_ulang_stream(id_kontak, pengolah_baris=lambda _: None)

    def update_kontak(self, kontak_baru: Kontak) -> None:
        """Memperbarui data kontak berdasarkan ID."""
        cek_nama = self._is_nama_terpakai(
            nama=kontak_baru.nama, id_kecuali=kontak_baru.id_kontak
        )

        if cek_nama:
            err = ErrorCode.DUPLICATE_DATA
            raise ValidationError(
                msg=err.format_msg(field=kontak_baru.nama), code=err.code
            )

        try:
            baris_baru = json.dumps(kontak_baru.to_dict(), ensure_ascii=False) + "\n"
        except (TypeError, ValueError) as e:
            err = ErrorCode.ERR_VALUE
            raise ErrValue(msg=err.format_msg(field="Kontak", err=e), code=err.code)

        self._tulis_ulang_stream(
            id_kontak=kontak_baru.id_kontak, pengolah_baris=lambda _: baris_baru
        )
