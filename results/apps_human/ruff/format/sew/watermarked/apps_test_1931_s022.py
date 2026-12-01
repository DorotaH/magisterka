import math

t = int(input())
import math

delay = list()
for _ in range(0, t):
    n, k = int(input()), 0
    while n > 0:
        x = math.floor(((24 * n + 1) ** (0.5) - 1) / 6)
        if x <= 0:
            break
        n -= x * (1 + 3 * x) / 2
        k = k + 1
    print(k)
