liste = ["1","3","5","20b","abc","10a","60"]

# 1: Liste elemanları içindeki sayısal değerleri bulunuz.

for x in liste:
    try:
        sonuc = int(x)
        print(sonuc)
    except ValueError:
        continue




# 2: Kullanıcı 'quit (q)' değerini girmedikçe aldığınız her inputun sayı olduğundan emin olunuz aksi halde hata mesajı yazın.
while True:
    sayi = input("Sayı (çıkmak için q): ").strip()

    if sayi.lower() == "q":
        print("Çıkış yapıldı.")
        break

    try:
        sonuc = float(sayi)
        print(f"Girilen sayı: {sonuc}")
    except ValueError:
        print("Geçersiz sayı, tekrar dene.")

        
# 3: Dictionary ve key bilgilerini parametre olarak alan get(dict, key) fonksiyonu hazırlayınız.

# urun = {"urunAdi":"samsung s20","fiyat":10000}

# d["fiyat"] => KeyError

# get(urun, "fiyat")   => None
# get(urun, "urunAdi") => samsung S20

urun = {"urunAdi":"samsung s20","fiyat":10000}

def get(liste, key):
    try:
        return liste[key]
    except KeyError:
        return None


sonuc = get(urun, "fiyat")
print(sonuc)  # 10000

sonuc = get(urun, "urunAdi")
print(sonuc)  # samsung s20

sonuc = get(urun, "stok")
print(sonuc)  # None
