from exception import ErrorCode, ValidationError
from helper import Helper


class Kontak:
    _counter = 0
    _prefix = "KNTK"

    def __init__(
        self,
        nama: str,
        nomor_telepon: str,
        email: str | None = None,
        id_kontak: str | None = None,
    ) -> None:
        self.id_kontak = id_kontak if id_kontak else self._generate_id()
        self.nama = nama
        self.nomor_telepon = nomor_telepon
        self.email = email if email is not None else ""

    @property
    def nama(self) -> str:
        return self._nama

    @nama.setter
    def nama(self, value: str) -> None:
        # pengecekan type data
        if isinstance(value, bool) or not isinstance(value, str):
            err = ErrorCode.INVALID_TYPE
            raise ValidationError(msg=err.format_msg(field="Nama"), code=err.code)

        # pengecekan EMPTY
        if not value.strip():
            err = ErrorCode.EMPTY_STRING
            raise ValidationError(msg=err.format_msg(field="Nama"), code=err.code)

        self._nama = value

    @property
    def nomor_telepon(self) -> str:
        return self._nomor_telepon

    @nomor_telepon.setter
    def nomor_telepon(self, value: str) -> None:
        if isinstance(value, bool) or not isinstance(value, str):
            err = ErrorCode.INVALID_TYPE
            raise ValidationError(
                msg=err.format_msg(field="Phone Number"), code=err.code
            )
        if not value.strip():
            err = ErrorCode.EMPTY_STRING
            raise ValidationError(
                msg=err.format_msg(field="Phone Number"), code=err.code
            )
        is_valid = Helper.validasi_tlpn(value)
        if not is_valid.get("valid"):
            err = ErrorCode.INVALID_PHONE_FORMAT
            raise ValidationError(
                msg=err.format_msg(field="Phone Number"), code=err.code
            )

        self._nomor_telepon = value

    @property
    def email(self) -> str:
        return self._email

    @email.setter
    def email(self, value: str) -> None:
        # jika email None, maka set ke string kosong
        if value is None:
            self._email = ""
            return
        # jika email tidak None, maka lakukan validasi
        if isinstance(value, bool) or not isinstance(value, str):
            err = ErrorCode.INVALID_TYPE
            raise ValidationError(msg=err.format_msg(field="Email"), code=err.code)

        self._email = value

    # membuat fungsi untuk mengubah object menjadi dictionary
    def to_dict(self) -> dict[str, str]:
        """Mengubah object Kontak menjadi dictionary, untuk disimpan ke file JSONL"""
        return {
            "id_kontak": self.id_kontak,
            "nama": self.nama,
            "nomor_telepon": self.nomor_telepon,
            "email": self.email,
        }

    @classmethod
    def _generate_id(cls) -> str:
        cls._counter += 1

        return f"{cls._prefix}-{cls._counter:04d}"

    @classmethod
    def set_counter(cls, nilai: int) -> None:
        """Menyetel ulang nilai counter ID terakhir."""
        cls._counter = nilai

    @classmethod
    def from_dict(cls, data: dict) -> "Kontak":
        """Mengubah dictionary menjadi object Kontak, untuk dibaca dari file JSONL"""
        return cls(
            id_kontak=data.get("id_kontak"),
            nama=data.get("nama", ""),
            nomor_telepon=data.get("nomor_telepon", ""),
            email=data.get("email", ""),
        )
