class BankaHesabi:
    def __init__(self, sahip: str, bakiye: float) -> None:
        self.sahip = sahip
        self.__bakiye = bakiye  # Doğrudan dışarıdan erişim için gizlenmiş alan

    def para_yatir(self, tutar: float) -> None:
        if tutar > 0:
            self.__bakiye += tutar

    def bakiye_goster(self) -> float:
        return self.__bakiye


hesap = BankaHesabi("Efe", 1000.0)
hesap.para_yatir(500.0)
print(hesap.sahip)         # Efe
print(hesap.bakiye_goster()) # 1500.0