from math import gcd

t = int(input())

for _ in range(t):
    r, b, k = list(map(int, input().split()))
    r, b = sorted([r, b])
    a = gcd(r, b)
    x = 1 + (b - a - 1) // r
    print("REBEL" if k <= x else "OBEY")
