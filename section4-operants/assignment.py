

score = 10
print("Initial:", score)   # 10

score += 5                 # score = score + 5
print("After += 5:", score)  # 15

score -= 3                 # score = score - 3
print("After -= 3:", score)  # 12

score *= 2                 # score = score * 2
print("After *= 2:", score)  # 24

score /= 4                 # score = score / 4 -> float (6.0)
print("After /= 4:", score)  # 6.0

score //= 4                # score = score // 4 -> floor division (1.0)
print("After //= 4:", score) # 1.0

count = 17
count %= 5                 # count = count % 5 -> remainder (2)
print("After %= 5:", count)  # 2

power = 2
power **= 3                # power = power ** 3 -> exponent (8)
print("After **= 3:", power) # 8