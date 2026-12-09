# Kütüphane / Kitap Ödünç Alma Uygulaması
# - books listesinde her kitabın id, title, author, is_available ve borrowed bilgileri tutulur.
# - show_books(books): Tüm kitapları ve durumlarını ("Müsait" / "Ödünçte" ve ödünç alan kişi varsa adı) listeler.
# - borrow_book(books): Kullanıcının girdiği kitap ID'sine göre kitap varsa ve müsaitse ödünç alır; değilse uygun mesaj verir.
# - return_book(books): Kullanıcının girdiği kitap ID'sine göre ödünçteki kitabı iade alır ve durumunu tekrar müsait yapar.
# - menu(books): Kullanıcı seçimine göre ilgili fonksiyonu çalıştırır veya 'q' ile çıkış yapar.

books = [
    {
        "id": 1,
        "title": "Clean Code",
        "author": "Robert C. Martin",
        "is_available": True,  #ödünç verilebilir
        "borrowed": None,      #müsaitken kimse almadı
    },
    {
        "id": 2,
        "title": "Automate the Boring Stuff with Python",
        "author": "Al Sweigart",
        "is_available": True,
        "borrowed": None,
    },
]


def show_books(books):
    print("\n" + "=" * 45)
    print("KİTAP LİSTESİ")
    print("=" * 45)
    for book in books:
        if book["is_available"]:
            status = "Müsait"
        else:
            status = f"Ödünçte ({book['borrowed']})"
        print(f"[{book['id']}] {book['title']} - {book['author']} | {status}")
    print("=" * 45)


def borrow_book(books):
    show_books(books)
    entered_id = int(input("\nÖdünç almak istediğiniz kitabın ID'sini giriniz: "))

    for book in books:
        if book["id"] == entered_id:
            if not book["is_available"]:
                print("Bu kitap şu an ödünçte.")
                return

            borrowed_name = input("Adınız Soyadınız: ").strip()
            book["is_available"] = False
            book["borrowed"] = borrowed_name
            print(f"'{book['title']}' kitabı {borrowed_name} adına ödünç verildi.")
            return

    print("Bu ID'ye ait kitap bulunamadı.")


def return_book(books):
    entered_id = int(input("\nİade etmek istediğiniz kitabın ID'si: "))

    for book in books:
        if book["id"] == entered_id:
            if book["is_available"]:
                print("Bu kitap zaten kütüphanede (müsait).")
                return

            previous_borrower = book["borrowed"]
            book["is_available"] = True
            book["borrowed"] = None
            print(f"'{book['title']}' kitabı ({previous_borrower}) iade alındı.")
            return

    print("Bu ID'ye ait kitap bulunamadı.")


def menu(books):
    while True:
        print("\n--- KÜTÜPHANE MENÜSÜ ---")
        print("1 - Kitapları Listele")
        print("2 - Kitap Ödünç Al")
        print("3 - Kitap İade Et")
        print("q - Çıkış")

        choice = input("Seçiminiz: ").strip().lower()

        if not choice:
            continue

        if choice == "1":
            show_books(books)
        elif choice == "2":
            borrow_book(books)
        elif choice == "3":
            return_book(books)
        elif choice == "q":
            print("Çıkış yapılıyor.")
            return
        else:
            print("Geçersiz seçim.")


menu(books)