# Bankamatik Uygulaması

# Hesap bilgileri tutulacak. (dict)
# menu, paraCekme, bakiyeSorgula, paraYatirma fonksiyonları tanımlanacak.
# çekilmek istenen tutar hesapta yoksa ek hesabın kullanılmak istendiği sorulacak.

hesaplar = [
    {
        "ad": "İbrahim petek",
        "hesapNo":"12345",
        "bakiye":20000,
        "ekHesap":5000,
        "username":"ibrahimpetek",
        "password":"1234",
    },
    {
        "ad": "Göktuğ petek",
        "hesapNo":"12345",
        "bakiye":30000,
        "ekHesap":10000,
        "username":"göktuğpetek",
        "password":"1234",
    },
]

def menu(hesap):
    print("\n")
    print(f"Merhaba, {hesap["ad"]}")

    print("1-Bakiye Sorgulama")
    print("2-Para Çekme")
    print("3-Para Yatırma")
    print("q-Çıkış")

    islem = (input("Yapmak istediğiniz işlem: ")).strip().lower()
 
    if islem == "1":
        bakiyeSorgula(hesap)
    elif islem == "2":
        paraCekme(hesap)
    elif islem == "3":
        paraYatirma(hesap)
    elif islem == "q":
        print("Çıkış yapılıyor lütfen bekleyiniz.")
        return
        
    else:
        print("Geçerli bir seçim yapınız")     

    menu(hesap)              

def bakiyeSorgula(hesap):
    print(f"Bakiyeniz: {hesap["bakiye"]}")
    print(f"Ek hesap bakiyeniz: {hesap["ekHesap"]}")

def paraCekme(hesap):
    miktar =float(input("Çekmek istediğiniz miktarı giriniz: "))

    if miktar <= 0:
        print("Geçerli bir tutar giriniz(0'dan büyük olmalıdır)")
        return

    if hesap["bakiye"] >=miktar:
        hesap["bakiye"] -= miktar
        print("Paranızı para alma bölümünden alınız...")
        print(f"Güncel bakiyeniz: {hesap['bakiye']}")

    else:
        toplam = hesap["bakiye"] + hesap["ekHesap"]

        if toplam >= miktar:
            ekHesapKullanim = input("Ek hesap kullanmak istiyor musunuz? e/h")
            if ekHesapKullanim == "e":
                kullanilacakMiktar = miktar - hesap["bakiye"]
                hesap["bakiye"] = 0
                hesap["ekHesap"] -= kullanilacakMiktar
                print("Paranızı alabilirsiniz...")
                print(f"Güncel bakiyeniz: {hesap['bakiye']}, Kalan ek hesap: {hesap['ekHesap']}")
            else:
                print("Üzgünüz bakiyeniz yetersiz.")    
        else:
            print("Üzgünüz bakiyeniz yetersiz.")        

def paraYatirma(hesap):
    yatirilacakMiktar = float(input("Yatırmak istediğiniz tutarı giriniz: "))

    if yatirilacakMiktar <= 0:
        print("Geçerli bir tutar giriniz.")
        return
    hesap["bakiye"] += yatirilacakMiktar
    print(f"Paranızı yatırdınız.Güncel bakiyeniz: {hesap["bakiye"]}")


def login():
    entered_username = input("username: ")
    entered_password = input("password: ")

    isLoggedIn = False

    for hesap in hesaplar:
        if (hesap["username"] == entered_username and hesap["password"] == entered_password):
            isLoggedIn = True
            menu(hesap)
            break

    if not(isLoggedIn):
        print("username yada password yanlış")

login()        