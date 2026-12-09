sayilar = [3,5,7,2,12,32,45]

# 1- "sayilar" listesindeki her bir elemanı yazdırınız.
# for s in sayilar:
#     print(s)


# 2- "sayilar" listesinde hangi sayılar 3' ün katıdır?
# for s in sayilar:
#     if s % 3 ==0:
#         print(s)


# 3- "sayilar" listesinde tüm sayıların toplamı nedir?
toplam = 0
for s in sayilar:
    toplam += s
print(toplam)

urunler = ["iphone 13","samsung s24","samsung s22","iphone 15","iphone 14"]

# 4- "urunler" listesindeki tüm iphone marka ürünleri listeleyiniz. (find, index)
for u in urunler:
    index = u.find('iphone')
    if index > -1:
     print(u)

# 5- "urunler" listesinde kaç adet samsung ürünü vardır?
adet = 0
for urun in urunler:
    index = urun.find('samsung')
    if index > -1:
        adet += 1

print(adet)     