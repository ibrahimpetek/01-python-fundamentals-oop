
yemekTarifi = {
    "yemekAdi":"Musakka",
    "yemekTarifi":"Tarif açıklaması",
    "resim":"1.jpg"
}
#access

result = yemekTarifi["yemekAdi"]
result = yemekTarifi.get("yemekAdi")
result = yemekTarifi.keys()
result = yemekTarifi.values()
result = yemekTarifi.items()

#update

# yemekTarifi["yemekAdi"] = "Mantı"
yemekTarifi.update({"yemekAdi":"Mantı"})

#delete

yemekTarifi.pop("yemekAdi")
result = yemekTarifi


print(result)