from enum import Enum, auto


class ErrorCode(Enum):
    INVALID_STR = (auto(), "{field} harus berupa teks (str).")
    EMPTY_STRING = (auto(), "{field} tidak boleh kosong atau hanya berisi spasi.")
    INVALID_PHONE_FORMAT = (auto(), "{field} tidak valid.")
    INVALID_TYPE = (auto(), "Tipe Data {field} tidak valid")
    ERR_PERMISION = (auto(), "Pastikan {file_path} sedang tidak di buka")
    ERR_OS = (auto(), "Error sistem saat membuka file: {err}")
    ERR_VALUE = (auto(), "Data {field} tidak valid untuk JSON: {err}")
    ERR_VALUE_CLS = (auto(), "Data {field} tidak valid untuk object CLASS")
    FILE_NOT_FOUND = (auto(), "File {field} tidak di temukan.")
    NOT_FOUND = (auto(), "{field} tidak di temukan.")
    IS_FILE_NOT_FOUND = (auto(), "File {field} Masih kosong.")

    UNICODE_ERR = (
        auto(),
        "Codec '{codec}' tidak dapat mendekode byte {byte} pada posisi {position}: {reason}",
    )
    DUPLICATE_DATA = (auto(), "{field} Sudah terdaftar")

    def __init__(self, _: object, templates: str) -> None:
        self._templates = templates

    @property
    def code(self) -> str:
        """Mengembalikan nama konstanta sebagai error code (INVALID_STR)"""
        return self.name

    def format_msg(self, **kwargs) -> str:
        return self._templates.format(**kwargs)
