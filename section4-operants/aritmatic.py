
a = 17
b = 5

print("Toplama (+):", a + b)         # 22
print("Çıkarma (-):", a - b)         # 12
print("Çarpma (*):", a * b)          # 85
print("Bölme (/):", a / b)           # 3.4 (her zaman float döner)
print("Tam Bölme (//):", a // b)     # 3 (aşağı yuvarlar)
print("Kalan / Mod (%):", a % b)     # 2
print("Üs Alma (**):", b ** 2)       # 25

# Tek / Çift sayı kontrolü örneği
number = 14
print("Çift mi?:", number % 2 == 0)  # True

# İşlem önceliği örneği
result = (2 + 3) * 2 ** 2
print("Sonuç:", result)              # 20