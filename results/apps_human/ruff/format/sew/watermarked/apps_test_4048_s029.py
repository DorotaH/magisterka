n = int(input())
import math

t = math.ceil(math.sqrt(n))
for i in range(t, 1, -1):
    if 0 == n % i:
        print(i - 1 + n // i - 1)
        break
else:
    print(n - 1)
