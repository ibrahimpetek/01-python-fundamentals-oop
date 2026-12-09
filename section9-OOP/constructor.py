# YAPICI METOD

class Product:
    def __init__(self, name, price, isActive):
        self.name = name
        self.price = price
        self.isActive = isActive
p1 = Product("Iphone 15","50000",True)        
p2 = Product("Iphone 15 Pro","60000",True)        
p3 = Product("Samsung S24","70000",False)        


urunler = [p1, p2, p3]

for urun in urunler:
    if urun.isActive:
        print(f"Ürün adı: {urun.name} ürün fiyatı: {urun.price} ")

