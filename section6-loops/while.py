counter = 1

while counter <= 5:
    print(f"Adım: {counter}")
    counter += 1


number = 0

while number < 6:
    number += 1
    if number == 3:
        continue  # 3'ü yazdırmadan sonraki tura geç
    if number == 5:
        break     # 5'te döngüyü tamamen bitir
    print(number)

    