from math import gcd

n = int(input())

for i in range(n):
    r, b, k = list(map(int, input().split()))
    if r == b:
        print("OBEY")
        continue
    if b > r:
        r, b = b, r
    # a > b
    g = gcd(r, b)
    m = 1 + (r - g - 1) // b
    if not m >= k:
        print("OBEY")
    else:
        print("REBEL")
