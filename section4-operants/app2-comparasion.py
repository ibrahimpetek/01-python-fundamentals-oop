# 1- Girilen 2 sayıdan hangisi büyüktür?
# number1 = int(input("1.sayı: "))
# number2 = int(input("2.sayı: "))

# result = (number1 > number2)
# print(result)

# 2- Girilen bir sayının tek çift kontrolünü yapınız.
# number = int(input("1.sayı: "))
# result = (number %2 == 0)
# print(f"Sayı çiftir: {result}")


# 3- Bir öğrencinin girilen 3 notuna göre başarı durumunu kontrol ediniz. 50 ve üstünde başarılı.
note1 = int(input("1.not: "))
note2 = int(input("2.not: "))
note3 = int(input("3.not: "))

average = (note1 + note2 + note3) / 3
print(f"Öğrencinin not ortalaması {round(average,2)}, başarı durumu {average >=50}")


