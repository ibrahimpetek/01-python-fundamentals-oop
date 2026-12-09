class Batarya:
    def __init__(self, kapasite: int) -> None:
        self.kapasite = kapasite

    def enerji_ver(self) -> str:
        return f"{self.kapasite} mAh batarya enerji veriyor."


class Telefon:
    def __init__(self, model: str, batarya: Batarya) -> None:
        self.model = model
        self.batarya = batarya  # Telefonun içinde bir Batarya nesnesi var

    def ac(self) -> str:
        return f"{self.model} açılıyor -> {self.batarya.enerji_ver()}"


pil = Batarya(5000)
tel = Telefon("Galaxy A55", pil)

print(tel.ac())