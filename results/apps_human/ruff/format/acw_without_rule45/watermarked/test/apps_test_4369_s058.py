n = int(input())
import math

if n % 2 != 0:
    n = 1 + n
print(math.floor(n / 2))
