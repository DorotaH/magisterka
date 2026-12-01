import math

a, n = int(input()), 0
if not a > 0:
    print("1")
else:
    b = int(math.sqrt((a**2) / 2))
    if b**2 + (b + 1) ** 2 <= a**2:
        n = b * 8 + 4
    else:
        n = b * 8
    print(n)
