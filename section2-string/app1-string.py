title = "Python ile Programlama Dersleri"

# 1- 'title' değişkeni içerisindeki karakter sayısı nedir?
# 2- 'title' içerisindeki 'Python' kelimesini alın.
# 3- 'title' değişkeninin ilk 5 ve son 5 karakterini alın.
# 4- 'title' değişkenini tersten yazdırınız.
# 5- Klavyeden girilen öğrenci bilgisine göre örnek verilen cümleyi yazdırınız.
#    Örnek: Çınar Turan isimli öğrencinin 1.notu 60, 2.notu 60 ve not ortalaması 60 olarak hesaplanmıştır.

#1
piece = len(title)
print(piece)

#2
print(title[0:6])

#3
print(title[:6])
print(title[-6:])

#4
print(title[::-1])

#5
name = input("İsminizi giriniz: ")
surname = input("Soyadanızı giriniz: ")

note1 = input("1.notunuz: ")
note2 = input("2.notunuz: ")

average = (float(note1) + float(note2))/2

final =f"{name} {surname} isimli öğrencinin 1.notu {note1}, 2.notu {note2} ve not ortalaması {average}"
print(final)

            

