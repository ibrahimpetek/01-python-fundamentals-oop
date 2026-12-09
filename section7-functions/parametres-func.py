def yasHesapla(dogumYili):
    return 2026 - dogumYili


def emekliligeKacYilKaldi(dogumYili,isim):
    yas = yasHesapla(dogumYili)
    kalanSure = 65 - yas
    if kalanSure > 0:
        return f"{isim}, emekliliğinize {kalanSure} yıl kaldı"
    else:
        return f"{isim}, zaten {abs(kalanSure)} yıl önce emekli oldunuz."

print(emekliligeKacYilKaldi(1991,"İbrahim"))    
print(emekliligeKacYilKaldi(1950,"Ayşe"))