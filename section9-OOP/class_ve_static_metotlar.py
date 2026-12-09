class Kullanici:
    varsayilan_rol = "uye"

    def __init__(self, kullanici_adi: str, rol: str | None = None) -> None:
        self.kullanici_adi = kullanici_adi
        self.rol = rol if rol is not None else self.varsayilan_rol

    def bilgi_yazdir(self) -> None:
        # Normal metot: nesneye (self) ait veriyi kullanır
        print(f"Kullanici: {self.kullanici_adi} | Rol: {self.rol}")

    @classmethod
    def metinden_uret(cls, ham_veri: str) -> "Kullanici":
        # Class method: sınıfın kendisiyle (cls) çalışır, alternatif nesne üretir
        # Beklenen format: "efe:admin"
        ad, rol = ham_veri.split(":")
        return cls(ad.strip(), rol.strip())

    @classmethod
    def varsayilan_rol_degistir(cls, yeni_rol: str) -> None:
        # Sınıf seviyesindeki ortak değişkeni günceller
        cls.varsayilan_rol = yeni_rol

    @staticmethod
    def kullanici_adi_gecerli_mi(ad: str) -> bool:
        # Static method: ne self ne cls alır, sınıfla ilgili bağımsız kontrol yapar
        return len(ad.strip()) >= 3 and " " not in ad.strip()


# 1. Static method kullanımı (nesne üretmeden doğrudan sınıf üzerinden)
print("Geçerli mi ('efe_k'):", Kullanici.kullanici_adi_gecerli_mi("efe_k"))
print("Geçerli mi ('a b'):", Kullanici.kullanici_adi_gecerli_mi("a b"))

# 2. Class method ile alternatif nesne üretme
k1 = Kullanici.metinden_uret("selin:editor")
k1.bilgi_yazdir()

# 3. Class method ile sınıf değişkenini güncelleme ve yeni nesne üretme
Kullanici.varsayilan_rol_degistir("standart_uye")
k2 = Kullanici("can")
k2.bilgi_yazdir()