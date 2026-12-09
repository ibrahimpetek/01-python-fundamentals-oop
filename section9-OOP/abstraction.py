from abc import ABC, abstractmethod


class OdemeYontemi(ABC):
    @abstractmethod
    def ode(self, tutar: float) -> None:
        pass


class KartOdeme(OdemeYontemi):
    def ode(self, tutar: float) -> None:
        print(f"Kart ile {tutar} TL ödendi.")


class NakitOdeme(OdemeYontemi):
    def ode(self, tutar: float) -> None:
        print(f"Nakit ile {tutar} TL ödendi.")


odeme = KartOdeme()
odeme.ode(250.0)