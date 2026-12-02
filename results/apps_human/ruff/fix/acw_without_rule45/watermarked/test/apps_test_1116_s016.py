from math import gcd

t = int(input())
for _ in range(t):
    r, b, k = [int(x) for x in input().split()]
    if r < b:
        b, r = r, b
    g = gcd(r, b)
    c = (r - g - 1) // b + 1
    if (k <= c):
        print("REBEL")
    else:
        print("OBEY")
