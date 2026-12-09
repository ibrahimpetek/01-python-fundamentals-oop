# 1- "Toyota, Bmw, Renault, Mercedes" elemanlarına sahip markalar isimli bir liste oluşturunuz.
cars = ["Toyota","Bmw","Renault","Mercedes"]
print(cars)

# 2- Liste kaç elemanlıdır?
print(len(cars))

# 3- Listenin ilk ve son elemanı nedir?
result1 = (cars[0])
result2 = (cars[-1])
print(result1 + "-" + result2)

# 4- "Renault" markasını "Audi" ile güncelleyiniz.
cars[2] = "Audi"
print(cars)

# 5- "Audi" listenin bir elemanı mıdır?
result = "Audi" in cars
print(result)

# 6- Listenin ilk 2 elemanını alınız.
print(cars[:2])

# 7- Listenin sonuna "Ford" ve "Citroen" markalarını ekleyiniz.
result = cars + ["Ford", "Citroen"]
print(result)

# 8- Listenin son elemanını siliniz.
del cars[-1]
print(cars)

# 9- Aşağıdaki verileri liste içerisinde saklayınız.
    # öğrenci1: Yiğit Bilgi 2010 [70,80,90]
    # öğrenci2: Ada Bilgi   2011 [70,70,80]
    # öğrenci3: Çınar Turan 2017 [60,60,90]

student1 = ["Yiğit", "Bilgi", 2010, [70,80,90]]
student2 = ["Ada", "Bilgi", 2011, [70,70,80]]
student3 = ["Çınar", "Petek", 2017, [60,60,90]]

students = [student1,student2,student3]
print(students)

# 10- Öğrencilerin yaşlarını hesaplayınız.
    # yasYigit = 2024 - ogrenci1[2]
    # yasAda = 2024 - ogrenci2[2]
    # yasCinar = 2024 - ogrenci3[2]

ageStudent1 = 2024 - students[0][2]
ageStudent2 = 2024 - students[1][2]
ageStudent3 = 2024 - students[2][2]

print(f"Yiğit'in yaşı: {ageStudent1}")
print(f"Ada'nın yaşı: {ageStudent2}")
print(f"Çınar'ın yaşı: {ageStudent3}")

# 11- Öğrencilerin not ortalamalarını hesaplayınız.

pointStudent1 = ( students[0][3][0] + students[0][3][1] + students[0][3][2])/3
pointStudent2 = (students[1][3][0] + students[1][3][1] + students[1][3][2])/3
pointStudent3 = (students[2][3][0] + students[2][3][1] + students[2][3][2])/3
print(pointStudent1)
print(pointStudent2)
print(pointStudent3)




