def input_pesanan(baris, kolom, aidil=""):
    print(f"\nMasukkan elemen {aidil}:")
    data = []

    for i in range(baris):
        row = []
        for j in range(kolom):
            while True:
                try:
                    val = int(input(f"[{i+1}][{j+1}]: "))
                    row.append(val)
                    break
                except ValueError:
                    print("Harus angka!")
        data.append(row)

    return data


def menu_ashoka():
    while True:
        print("\n=== MENU ASHOKA COFFEE ===")
        print("1. Espresso (15000)")
        print("2. Caramel Latte (25000)")
        print("3. Latte (22000)")
        print("4. Americano (18000)")
        print("5. Penjumlahan Matriks")
        print("6. Pengurangan Matriks")
        print("7. Perkalian Matriks")
        print("0. Exit")

        pilihan = input("\nMasukkan pilihan: ")

        if pilihan == '0':
            print("Terima kasih sudah berkunjung ☕")
            break

       
        elif pilihan in ['1', '2', '3', '4']:
            baris = int(input("Masukkan baris: "))
            kolom = int(input("Masukkan kolom: "))

            pesanan = input_pesanan(baris, kolom, "Pesanan")

            if pilihan == '1':
                harga = 15000
                nama = "Espresso"
            elif pilihan == '2':
                harga = 25000
                nama = "Caramel Latte"
            elif pilihan == '3':
                harga = 22000
                nama = "Latte"
            elif pilihan == '4':
                harga = 18000
                nama = "Americano"

            total_item = sum(sum(row) for row in pesanan)
            total_harga = total_item * harga

            print("\n=== TABEL PESANAN ===")
            for row in pesanan:
                print(row)

            print("\n=== STRUK ===")
            print("Menu:", nama)
            print("Total item:", total_item)
            print("Total bayar:", total_harga)


        elif pilihan in ['5', '6', '7']:
            baris = int(input("Masukkan baris: "))
            kolom = int(input("Masukkan kolom: "))

            A = input_pesanan(baris, kolom, "Matriks A")
            B = input_pesanan(baris, kolom, "Matriks B")

            hasil = []

            for i in range(baris):
                row = []
                for j in range(kolom):
                    if pilihan == '5':
                        row.append(A[i][j] + B[i][j])
                    elif pilihan == '6':
                        row.append(A[i][j] - B[i][j])
                    elif pilihan == '7':
                        row.append(A[i][j] * B[i][j])
                hasil.append(row)

            print("\n=== HASIL MATRIKS ===")
            for r in hasil:
                print(r)

        else:
            print("Pilihan tidak valid!")


if __name__ == "__main__":
    menu_ashoka()