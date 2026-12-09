from methods import *

sonuc = urunleriGetir()

urunEkle("Iphone 20",90000)



urunGuncelle(1,"ıphone 15 pro",80000)
for i in sonuc:
    print(i["urunAdi"])