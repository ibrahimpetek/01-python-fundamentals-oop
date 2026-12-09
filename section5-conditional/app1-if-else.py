# Bir aracın yakıt tipine göre (benzin,dizel,lpg) belirtilen bir mesafede ne kadar yakıt masrafı olduğunu hesaplayan uygulamayı yapınız.
# benzin    : 39.35
# dizel     : 41.71
# lpg       : 20.28
# Fuel cost calculator by fuel type (benzin, dizel, lpg)

petrol_price = 39.35
diesel_price = 41.71
lpg_price = 20.28

avg_consumption = float(input("100 km'deki ortalama yakıt tüketimi (L): "))
distance_km = float(input("Gidilecek mesafe (km): "))
fuel_type = input("Yakıt tipi (benzin / dizel / lpg): ").strip().lower()

total_fuel_liters = distance_km * (avg_consumption / 100)
total_fuel_cost = 0.0
is_valid_fuel = True

if fuel_type == "benzin":
    total_fuel_cost = petrol_price * total_fuel_liters
elif fuel_type == "dizel":
    total_fuel_cost = diesel_price * total_fuel_liters
elif fuel_type == "lpg":
    total_fuel_cost = lpg_price * total_fuel_liters
else:
    is_valid_fuel = False
    print("Yanlış yakıt tipi girdiniz.")

if is_valid_fuel:
    print(f"Toplam yakıt tüketimi: {round(total_fuel_liters, 2)} L")
    print(f"Toplam yakıt ücreti: {round(total_fuel_cost, 2)} TL")

# Bir öğrencinin 2 yazılı bir sözlü notunu alarak ortalama hesaplayınız ve hesaplanan ortalamaya göre not aralığına karşılık gelen değerlendirmeyi yazdırınız.

#    0 -24  => 0
#    25-44  => 1
#    45-54  => 2
#    55-69  => 3
#    70-84  => 4
#    85-100 => 5

# Grade evaluation from 2 written exams and 1 oral exam

written1 = float(input("1. yazılı notu: "))
written2 = float(input("2. yazılı notu: "))
oral = float(input("Sözlü notu: "))

average = (written1 + written2 + oral) / 3

if average < 0 or average > 100:
    print("Geçersiz not ortalaması. Notlar 0-100 aralığında olmalıdır.")
elif average >= 85:
    grade = 5
elif average >= 70:
    grade = 4
elif average >= 55:
    grade = 3
elif average >= 45:
    grade = 2
elif average >= 25:
    grade = 1
else:
    grade = 0

if 0 <= average <= 100:
    print(f"Ortalama: {round(average, 2)} | Değerlendirme notu: {grade}")