a = [1, 2, 3]
b = a          # Aynı listeye referans
c = [1, 2, 3]  # Değeri aynı ama bellekte yeni bir liste

print(a == c)      # True  -> değerleri eşit
print(a is c)      # False -> bellekte farklı iki liste nesnesi
print(a is b)      # True  -> aynı nesneye işaret ediyor
print(a is not c)  # True



skills = ["python", "docker", "sql"]
user = {"name": "İbrahim", "role": "backend"}

print("docker" in skills)      # True
print("java" not in skills)      # True
print("py" in "python")          # True (string içinde alt metin arar)
print("role" in user)            # True (dict'te varsayılan olarak KEY arar)
print("backend" in user)         # False (değerleri aramak için .values() gerekir)
print("backend" in user.values())# True