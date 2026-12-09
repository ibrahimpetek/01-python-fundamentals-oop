class Calisan:
    def __init__(self, ad: str, maas: float) -> None:
        self.ad = ad
        self.maas = maas

    def ozet(self) -> str:
        return f"{self.ad} - {self.maas} TL"


class Yazilimci(Calisan):
    def __init__(self, ad: str, maas: float, dil: str) -> None:
        super().__init__(ad, maas)
        self.dil = dil


dev = Yazilimci("Selin", 60000.0, "Python")
print(dev.ozet())  # Selin - 60000.0 TL (Calisan sınıfından geldi)
print(dev.dil)     # Python (Yazilimci sınıfına özel)