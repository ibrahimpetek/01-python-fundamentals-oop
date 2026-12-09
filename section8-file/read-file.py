
f = open("log.txt",encoding="utf-8")

print(f.read())
f.seek(0)
print(f.read())
f.seek(10)
f.readline()
f.readlines()
f.close()