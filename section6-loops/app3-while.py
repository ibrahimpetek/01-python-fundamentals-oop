# 1- Başlangıç ve bitiş değerlerini kullanıcıdan alınız ve bu değerler arasındaki tüm çift sayıları yazdırınız.

# start = int(input("Başlangıç değerini giriniz: "))
# finish = int(input("Bitiş değerini giriniz: "))

# i = start
# while (i < finish):
#     if(i % 2 == 0):
#         print(i)
#     i +=1


# 2- (1-100) arasındaki sayıları azalan şekilde yazdırınız.

# i = 100
# while (i > 0):
#     print(i)
#     i-= 1

# 3- Kullanıcıdan alacağınız 5 sayıyı ekranda sıralı bir şekilde yazdırın.


target_count = 5
numbers = []

while len(numbers) < target_count:
    number = int(input(f"{len(numbers) + 1}. sayıyı girin: "))
    numbers.append(number)

numbers.sort()

print("Sıralı sayılar:", numbers)

# 4- Klavyeden girişi istenen username bilgisi için boşluk girildiği sürece tekrar username girişi isteyiniz.

username = ""

while not username:
    username = input("kullanıcı adı: ")

print("girilen username: " + username)

