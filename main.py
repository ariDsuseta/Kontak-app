from storage.kontak_storage import KontakStorage
from ui import KontakCLI


def main():
    repo = KontakStorage("data/My_kontak.jsonl")
    app = KontakCLI(repo=repo)
    app.jalankan()


if __name__ == "__main__":
    main()
