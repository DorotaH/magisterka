import math

x = int(input())
if 1 <= x % 11 <= 6:
    print(2 * math.ceil(x / 11) - 1)
else:
    print(2 * math.ceil(x / 11))
