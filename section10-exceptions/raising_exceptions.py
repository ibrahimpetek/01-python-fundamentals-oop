

# x = 10

# if x > 5:
#     raise Exception("x  5 den büyük olamaz")

def renklendir(text,color):
    colors = ("blue","red","white","black","orange")

    if type(text) is not str:
        raise TypeError("Text str tipinde olmalıdır")
    if type(color) is not str:
        raise TypeError("Color str tipinde olmalıdır")

    if color not in colors:
        raise ValueError("Geçersiz renk")
    print(f"{text} {color} olarak yazıldı.")

try:
    renklendir("selam","red")
    renklendir("merhaba","green")
except (TypeError,ValueError) as e:
    print(e)
