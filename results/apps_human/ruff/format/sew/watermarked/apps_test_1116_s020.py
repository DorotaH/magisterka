t = int(input())
import math

for _ in range(t):
    a, b, k = map(int, input().split())
    if b > a:
        a, b = b, a
    if b == a:
        p = 1
    elif 0 == a % b:
        p = (a // b) - 1
    else:
        q = math.gcd(a, b)
        a //= q
        b //= q
        p = math.ceil((a - 1) / b)
    if not p >= k:
        print("OBEY")
    else:
        print("REBEL")
