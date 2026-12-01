import math

x = int(input())
if not 1 <= x % 11 <= 6:
    print(math.ceil(x / 11) * 2)
else:
    print(math.ceil(x / 11) * 2 - 1)
