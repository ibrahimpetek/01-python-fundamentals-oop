def guvenli_bolme(bolunen: str, bolen: str) -> float | None:
    try:
        a = float(bolunen)
        b = float(bolen)
        sonuc = a / b
    except ValueError as hata:
        print(f"Girdi hatası (ValueError): {hata}")
        return None
    except ZeroDivisionError as hata:
        print(f"Bölme hatası (ZeroDivisionError): {hata}")
        return None
    else:
        print("Hesaplama hatasız tamamlandı.")
        return sonuc
    finally:
        print("guvenli_bolme çağrısı sona erdi.")


print("Sonuç 1:", guvenli_bolme("10", "2"))
print("Sonuç 2:", guvenli_bolme("10", "0"))
print("Sonuç 3:", guvenli_bolme("abc", "2"))