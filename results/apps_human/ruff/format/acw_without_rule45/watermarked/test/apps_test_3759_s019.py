import math

a = int(input())
n = 0
if a > 0:
    b = int(math.sqrt((a**2) / 2))
    n = b * 8 + 4 if b**2 + (1 + b) ** 2 <= a**2 else b * 8
    print(n)
else:
    print("1")
