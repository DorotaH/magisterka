import sys
import math

n = int(input())

for _ in range(n):
    r, b, k = map(int, input().split())

    if r > b:
        r, b = b, r

    lcm = r * b // math.gcd(r, b)
    if 1 + (b - math.gcd(r, b) - 1) // r >= k:
        print("REBEL")
    else:
        print("OBEY")
