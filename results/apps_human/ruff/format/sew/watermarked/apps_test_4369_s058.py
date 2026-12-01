n = int(input())
import math

if not n % 2 == 0:
    n = n + 1
    print(math.floor(n / 2))

else:
    print(math.floor(n / 2))
