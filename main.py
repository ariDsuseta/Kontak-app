from exception import ValidationError
from models import Kontak
from storage import KontakStorage

storage = KontakStorage()

try:
    kontak_baru = Kontak("Jhon Lodong", "081234567891", "")
    storage.tambah(kontak=kontak_baru)
    # kontak = storage.cari_kontak("jhon")
    # if kontak:
    #     print(kontak.__dict__)

    # print("Kontak berhasil di simpan")
except ValidationError as e:
    print(f"Gagal Menyimpan: {e}")
