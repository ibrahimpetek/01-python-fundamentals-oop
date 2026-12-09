numbers = [4,6,8,2,56,78,90]
names = ["Ahmet","Canan","Zeynep","Gökhan"]

result = min(numbers)
result = min(names)
result = max(names)
result = max(numbers)


#ekleme
numbers.append(12)
names.append("Çınar")

numbers.insert(0,100)
numbers.insert(-1,100)
numbers.insert(-3,100)
numbers.insert(len(numbers),100)

#silme
numbers.pop()
numbers.pop(0)

names.remove("Çınar")

#sıralama
numbers.sort()
names.sort()
numbers.reverse()

#arama
result = numbers.index(4)

print(result)