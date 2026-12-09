nums = {10, 20, 30}

nums.add(40)              # Tek eleman ekler -> {10, 20, 30, 40} (sıra değişebilir)
nums.update([50, 60])     # Birden fazla iterable elemandan ekler
nums.remove(20)           # Varsa siler; yoksa KeyError verir
nums.discard(999)         # Varsa siler; yoksa hata vermez
removed = nums.pop()      # Rastgele bir elemanı siler ve döndürür

backup = nums.copy()      # Kopyasını oluşturur
nums.clear()              # Tüm elemanları siler -> set()


a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a.union(b))                 # Birleşim: {1, 2, 3, 4, 5, 6}  (`a | b`)
print(a.intersection(b))          # Kesişim: {3, 4}              (`a & b`)
print(a.difference(b))            # a'da olup b'de olmayan: {1, 2} (`a - b`)
print(a.symmetric_difference(b))  # Sadece birinde olanlar: {1, 2, 5, 6} (`a ^ b`)


a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

a.update(b)                      # `a |= b` ile aynı (birleşimi a'ya yazar)
a.intersection_update(b)         # `a &= b` ile aynı (kesişimi a'ya yazar)
a.difference_update(b)           # `a -= b` ile aynı (farkı a'ya yazar)
a.symmetric_difference_update(b) # `a ^= b` ile aynı (simetrik farkı a'ya yazar)


x = {1, 2}
y = {1, 2, 3, 4}
z = {8, 9}

print(x.issubset(y))    # x, y'nin alt kümesi mi? -> True  (`x <= y`)
print(y.issuperset(x))  # y, x'in üst kümesi mi? -> True  (`y >= x`)
print(x.isdisjoint(z))  # x ve z'nin ortak elemanı yok mu? -> True