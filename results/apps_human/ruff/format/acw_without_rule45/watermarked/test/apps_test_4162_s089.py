n = int(input())
a = list(map(int, input().split()))

import math


def lcm(x, y):
    return (y * x) // math.gcd(x, y)


l = 1
for i in range(n):
    l = lcm(l, a[i])

ans = sum((l - 1) % a[i] for i in range(n))
print(ans)
