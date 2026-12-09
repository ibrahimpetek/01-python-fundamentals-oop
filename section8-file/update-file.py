# with open("markalar.txt","a",encoding="utf-8") as file:
#     file.write("6-bmw")  

# with open("markalar.txt","r+",encoding="utf-8") as file:
#       markalar = file.read()
#       markalar = "1-toyota\n" + markalar
#       file.seek(0)
#       file.write(markalar)

with open("markalar.txt","r+",encoding="utf-8") as file:
      markalar = file.readlines()
      markalar.insert(2,"3-reno\n")
      file.seek(0)
      file.writelines(markalar)


with open("markalar.txt","r",encoding="utf-8") as file:
      print(file.read()) 