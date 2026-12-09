def baslik(metin: str) -> None:
    print(f"\n--- {metin} ---")


# 1. ValueError: Veri tipi uygun gibi görünse de değeri o işlem için geçersizdir.
baslik("ValueError")
try:
    yas = int("yirmi")
except ValueError as e:
    print(f"Hata: {type(e).__name__} | Mesaj: {e}")


# 2. TypeError: İşlem veya operatör uyumsuz veri tipleriyle kullanılır.
baslik("TypeError")
try:
    toplam = "Puan: " + 100
except TypeError as e:
    print(f"Hata: {type(e).__name__} | Mesaj: {e}")


# 3. NameError: Henüz tanımlanmamış veya kapsamda olmayan bir isim kullanılır.
baslik("NameError")
try:
    print(tanimlanmamis_degisken)  # type: ignore[name-defined]
except NameError as e:
    print(f"Hata: {type(e).__name__} | Mesaj: {e}")


# 4. ZeroDivisionError: Bir sayı sıfıra bölünmeye çalışılır.
baslik("ZeroDivisionError")
try:
    oran = 50 / 0
except ZeroDivisionError as e:
    print(f"Hata: {type(e).__name__} | Mesaj: {e}")


# 5. KeyError: Sözlükte (dict) olmayan bir anahtara doğrudan erişilmeye çalışılır.
baslik("KeyError")
kullanici = {"ad": "Efe", "rol": "admin"}
try:
    print(kullanici["email"])
except KeyError as e:
    print(f"Hata: {type(e).__name__} | Mesaj: {e}")


# 6. IndexError: Liste veya demette sınır dışı bir indekse erişilir.
baslik("IndexError")
sayilar = [10, 20, 30]
try:
    print(sayilar[5])
except IndexError as e:
    print(f"Hata: {type(e).__name__} | Mesaj: {e}")


# 7. AttributeError: Nesnede bulunmayan bir özellik veya metot çağrılır.
baslik("AttributeError")
metin = "merhaba"
try:
    print(metin.olmayan_metot())  # type: ignore[attr-defined]
except AttributeError as e:
    print(f"Hata: {type(e).__name__} | Mesaj: {e}")


# 8. FileNotFoundError: Var olmayan bir dosya açılmaya çalışılır.
baslik("FileNotFoundError")
try:
    with open("kesinlikle_olmayan_dosya_12345.txt", "r", encoding="utf-8") as f:
        print(f.read())
except FileNotFoundError as e:
    print(f"Hata: {type(e).__name__} | Mesaj: {e}")