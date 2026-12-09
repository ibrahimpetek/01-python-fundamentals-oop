courseName = "BtkAkademi Python ile Programlama Dersleri çalışmaları"
website = "https://www.btkakademi.gov.tr/"

# 1- ' Btk Akademi ' karakter dizisinin baş ve sondaki boşluk karakterlerini siliniz. (strip)
# 2- kursAdi değişkenindeki tüm karakterleri küçük harfe çeviriniz.
# 3- website değişkeninde kaç tane '.' karakteri vardır?
# 4- website değişkeni 'https' ile mi başlıyor?
# 5- website 'tr' ile mi bitiyor?
# 6- kursAdi içerisindeki tüm karakterler harflerden mi oluşuyor?
# 7- kursAdi değişkenindeki tüm boşlukları '-' ile değiştiriniz.
# 8- kursAdi değişkenindeki Python kelimesini ReactJs ile değiştiriniz.
# 9- website değişkeni 'www' içeriyor mu?
# 10- kursAdi değişkenini listeye çeviriniz.

#1
print(courseName.strip())

2#
print(courseName.lower())

#3
print(website.count("."))

#4
print(website.startswith("https"))

#5
print(website.endswith("tr"))

#6
print(courseName.isalpha())

#7
print(courseName.replace(" " , "-"))

#8
print(courseName.replace("Python","ReactJs"))

#9
print(website.find("www"))

#10
print(courseName.split(","))

