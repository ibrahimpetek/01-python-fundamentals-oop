# 1- Yaşı 18' den büyük ya da veli izni varsa bir işte çalışabilir durumunu kontrol ediniz.
# parental__consent = False
# age = 18
# result = (age >= 18) or (parental__consent)
# print(result)

# 2- Ders notu 50-100 arasındaysa geçti değilse kalsın bilgisini yazdırınız.
# note = 55
# result = (note >= 50 and note <=100)
# print(result)

# 3- Not ortalaması en az 70 puan ve zayıfı yoksa teşekkür belgesi alabilme durumunu kontrol ediniz.
# average = 75
# failing_grades = 0
# result = (average >= 70) and (failing_grades == 0)
# print(result)

# 4- İşe girmek için en az önlisans ya da lisans mezunu olma durumunu kontrol ediniz. Sigara kullanmama koşulu.
education = "önlisans"
cigarette  = False
result = (education == "önlisans" or education == "lisans") and (not(cigarette))

# 5- Uygulamaya giriş kontrolünü "username yada email" ve "parola" için yapalım.

email = "info@sadikturan.com"
username = "sadikturan"
password = "12345"
girilen_bilgi = input("email yada username: ")
girilen_parola = input("parola: ")
sonuc = (email == girilen_bilgi or username == girilen_bilgi) and (password == girilen_parola)

print(sonuc)