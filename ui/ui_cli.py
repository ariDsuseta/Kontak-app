from exception.err_code import ErrorCode
from exception.exceptions import ErrValue
from models.kontak import Kontak
from storage.kontak_storage import KontakStorage


class KontakCLI:
    def __init__(self, repo: KontakStorage) -> None:
        self.repo = repo

    @property
    def repo(self) -> KontakStorage:
        return self._repo

    @repo.setter
    def repo(self, value: KontakStorage) -> None:
        if not isinstance(value, KontakStorage):
            err = ErrorCode.ERR_VALUE_CLS
            raise ErrValue(msg=err.format_msg(field=type(value)), code=err.code)

        self._repo = value

    def jalankan(self) -> None:
        while True:
            self._tampilkan_menu()
            pilih = input("Pilih Menu (1-6): ")
            try:
                match pilih:
                    case "1":
                        self._menu_tambah()
                    case "2":
                        self._menu_tampilkan_semua()
                    case "3":
                        self._menu_cari()
                    case "4":
                        self._menu_update()
                    case "5":
                        self._menu_hapus()
                    case "6":
                        print("Terima kasih! Program selesai.")
                        break
                    case _:
                        print("Pilhan tidak valid, silahkan masukan angka 1 - 6")

            except Exception as e:
                print(f"\n[Gagal] {getattr(e, 'msg', str(e))}")

            input("\nTekan Enter untuk melanjutkan...")

    def _tampilkan_menu(self) -> None:
        print("\n" + "=" * 40)
        print("       APLIKASI MANAJEMEN KONTAK")
        print("=" * 40)
        print("1. Tambah Kontak Baru")
        print("2. Tampilkan Semua Kontak")
        print("3. Cari Kontak (ID / Nama)")
        print("4. Ubah Data Kontak")
        print("5. Hapus Kontak")
        print("6. Keluar")
        print("=" * 40)

    def _menu_tambah(self) -> None:
        print("\n-----| TAMBAH KONTAK BARU |-----")
        nama = input(f"{'Nama':<16} : ").strip()
        telepon = input(f"{'Nomor Telepon':<16} : ").strip()
        email = input(f"{'Email (opsional)':<16} : ").strip()

        kontak_baru = Kontak(nama=nama, nomor_telepon=telepon, email=email)

        self.repo.tambah(kontak=kontak_baru)
        print(
            f"\n[SUKSES] Kontak '{kontak_baru.nama}' berhasil disimpan (ID: {kontak_baru.id_kontak})."
        )

    def _menu_tampilkan_semua(self) -> None:
        print("-----| DAFTAR KONTAK |-----")
        daftar_kontak = self.repo.ambil_semua()

        if not daftar_kontak:
            print("Belum ada kontak tersimpan")
            return

        print(f"{'ID':<12} | {'Nama':<25} | {'No. Telepon':<15} | {'Email'}")
        print("-" * 75)

        for k in daftar_kontak:
            print(
                f"{k.id_kontak:<12} | {k.nama:<25} | {k.nomor_telepon:<15} | {k.email}"
            )

    def _menu_cari(self) -> None:
        print("-----| CARI KONTAK ID | NAMA |-----")
        kata_kunci = input("Masukan ID atau Nama: ")
        kontak = self.repo.cari_kontak(kata_kunci)

        if kontak:
            print("\nDetail Kontak:")
            print(f"{'ID':<7} : {kontak.id_kontak}")
            print(f"{'Nama':<7} : {kontak.nama}")
            print(f"{'Telepon':<7} : {kontak.nomor_telepon}")
            print(f"{'Email':<7} : {kontak.email or '-'}")

        if kontak is None:
            print(f"Kontak [{kata_kunci}] tidak di temukan")

    def _menu_update(self) -> None:
        print("-----| UPDATE KONTAK |-----")
        id_kontak = input("Masukkan ID Kontak (misal KNTK-0001): ").strip()
        kontak = self.repo.cari_kontak(id_kontak)

        if kontak is None or kontak.id_kontak != id_kontak:
            print(f"Kontak dengan ID '{id_kontak}' tidak ditemukan.")
            return

        print("(Tekan Enter jika tidak ingin mengubah data)")
        nama_baru = input(f"Nama [{kontak.nama}]: ").strip()
        telepon_baru = input(f"No. Telepon [{kontak.nomor_telepon}]: ").strip()
        email_baru = input(f"Email [{kontak.email or '-'}]: ").strip()

        # Update hanya atribut yang diisi pengguna (validasi @property tetap berjalan)
        if nama_baru:
            kontak.nama = nama_baru
        if telepon_baru:
            kontak.nomor_telepon = telepon_baru
        if email_baru:
            kontak.email = email_baru

        self.repo.update_kontak(kontak)
        print(f"\n[SUKSES] Data kontak {kontak.id_kontak} berhasil diperbarui.")

    def _menu_hapus(self) -> None:
        print("\n--- HAPUS KONTAK ---")
        id_kontak = input("Masukkan ID Kontak yang akan dihapus: ").strip()
        konfirmasi = (
            input(f"Yakin ingin menghapus {id_kontak}? (y/n): ").strip().lower()
        )

        if konfirmasi != "y":
            print("Penghapusan dibatalkan.")
            return

        self.repo.hapus_kontak(id_kontak)
        print(f"\n[SUKSES] Kontak {id_kontak} telah dihapus.")
