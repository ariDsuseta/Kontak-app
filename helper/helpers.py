from typing import Any

import phonenumbers
from phonenumbers import carrier, geocoder


class Helper:
    @staticmethod
    def validasi_tlpn(nomor, kode_negara="ID") -> dict[str, Any]:
        try:
            nomor_parsing = phonenumbers.parse(nomor, kode_negara)
            is_valid = phonenumbers.is_valid_number(nomor_parsing)

            if is_valid:
                format_e164 = phonenumbers.format_number(
                    nomor_parsing, phonenumbers.PhoneNumberFormat.E164
                )
                operator = carrier.name_for_number(nomor_parsing, kode_negara)
                lokasi = geocoder.description_for_number(nomor_parsing, kode_negara)

                return {
                    "valid": True,
                    "format_standar": format_e164,
                    "operator": operator,
                    "lokasi": lokasi,
                }
            else:
                return {"valid": False, "msg": "nomor tidak terdaftar atau tidak valid"}
        except phonenumbers.NumberParseException as e:
            return {"valid": False, "msg": f"Format salah: {e}"}
