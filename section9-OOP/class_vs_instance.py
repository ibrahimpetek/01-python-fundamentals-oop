class Ogrenci:
    okul_adi = "Atatürk Lisesi"  # Sınıf değişkeni (ortak)

    def __init__(self, ad: str, sinif: str) -> None:
        self.ad = ad          # Nesne değişkeni (kişiye özel)
        self.sinif = sinif    # Nesne değişkeni (kişiye özel)


o1 = Ogrenci("Can", "10-A")
o2 = Ogrenci("Zeynep", "11-B")

print(o1.okul_adi, o1.ad, o1.sinif)
print(o2.okul_adi, o2.ad, o2.sinif)