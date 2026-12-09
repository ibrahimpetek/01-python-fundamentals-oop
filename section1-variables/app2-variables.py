"""
    Uygulama 1: Yarı çapı verilen bir dairenin alan ve çevresini hesaplayınız.
    Alan: πr²
    Çevre: 2πr

    Uygulama 2: Klavyeden girilen km bilgisini mil cinsinden hesaplayınız.
    mil = km / 1.609344
"""

#UYGULAMA1

# PI = 3.14
# radius = float(input("Yarıçap giriniz: "))
# area = PI * (radius ** radius)
# circumference = 2 * PI * radius
# print("Alan: " + str(area))
# print("Çevre: " + str(circumference))

#UYGULAMA2

KM_PER_MILE = 1.609
kilometres = float(input("Km giriniz: "))
miles = kilometres/KM_PER_MILE
print("Mil dönüşümü: " + str(miles))

