numbers = [4, 9, 15, 22, 30]

for num in numbers:
    if num > 20:
        print(f"Eşik aşıldı, durduruluyor: {num}")
        break
    print(f"Kontrol edilen sayı: {num}")

print("Döngü bitti.")




numbers = [1, 2, 3, 4, 5, 6]

for num in numbers:
    if num % 2 == 0:
        continue  # Çift sayıları atla
    print(f"Tek sayı: {num}")