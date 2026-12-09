"""
Aşağıdaki müşterinin bilgilerini ve satın aldığı ürün bilgilerini değişkenler içerisinde saklayınız.
Toplam ödenen ücret nedir?
Ödenen miktarın kdv oranı nedir? (%18)

İbrahim PETEK
05321234567
info@ibrhmptk.com
İstanbul

Satın Alınan Ürünler

Ürün adı: Kablosuz Mouse
Fiyatı: 550 TL

Ürün adı: Kablosuz Klavye
Fiyatı: 650 TL

Ürün adı: Dizüstü Bilgisayar
Fiyatı: 55.000 TL

"""


customerName = "İbrahim"
customerSurname = "PETEK"
customerPhoneNumber = "05321234567"
customerEmail = "info@ibrhmptk.com"
customerCity = "İstanbul"

product1Name = "Kablosuz mause"
product1Price = 550

product2Name = "Kablosuz klavye"
product2Price = 650

product3Name = "Dizüstü bilgisayar"
product3Price = 55000

totalPrice = product1Price + product2Price + product3Price
vatRate = 0.18

print("Toplam ödenen ücret: " + str(totalPrice))
print("Toplam KDV oranı: " + str(totalPrice * vatRate))
