def tambah(a: float, b: float) -> float:
    """Mengembalikan hasil tambah dua nombor."""
    return a + b


def tolak(a: float, b: float) -> float:
    """Mengembalikan hasil tolak dua nombor."""
    return a - b


def darab(a: float, b: float) -> float:
    """Mengembalikan hasil darab dua nombor."""
    return a * b


def bahagi(a: float, b: float) -> float:
    """Mengembalikan hasil bahagi dua nombor. Menjana ralat jika bahagi dengan sifar."""
    if b == 0:
        raise ValueError("Ralat: Pembahagian dengan sifar tidak dibenarkan.")
    return a / b


def papar_menu() -> None:
    print("\n=== Kalkulator Ringkas ===")
    print("1. Tambah (+)")
    print("2. Tolak (-)")
    print("3. Darab (*)")
    print("4. Bahagi (/)")
    print("5. Keluar")


def main() -> None:
    operasi = {
        "1": ("Tambah", tambah),
        "2": ("Tolak", tolak),
        "3": ("Darab", darab),
        "4": ("Bahagi", bahagi),
    }

    while True:
        papar_menu()
        pilihan = input("Pilih operasi (1-5): ").strip()

        if pilihan == "5":
            print("Terima kasih kerana menggunakan kalkulator!")
            break

        if pilihan not in operasi:
            print("Pilihan tidak sah. Sila cuba lagi.")
            continue

        nama_operasi, fungsi = operasi[pilihan]

        try:
            num1 = float(input("Masukkan nombor pertama: "))
            num2 = float(input("Masukkan nombor kedua: "))
            hasil = fungsi(num1, num2)
            print(f"Hasil {nama_operasi}: {hasil}")
        except ValueError as err:
            if "could not convert" in str(err):
                print("Ralat: Sila masukkan input nombor yang sah.")
            else:
                print(err)


if __name__ == "__main__":
    main()
