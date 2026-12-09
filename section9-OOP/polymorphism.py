class Hayvan:
    def __init__(self, ad: str) -> None:
        self.ad = ad

    def ses_cikar(self) -> str:
        return "Ses çıkarıyor"


class Kopek(Hayvan):
    def ses_cikar(self) -> str:
        return f"{self.ad}: Hav hav!"


class Kedi(Hayvan):
    def ses_cikar(self) -> str:
        return f"{self.ad}: Miyav!"


hayvanlar: list[Hayvan] = [Kopek("Karabas"), Kedi("Pamuk")]

for hayvan in hayvanlar:
    print(hayvan.ses_cikar())