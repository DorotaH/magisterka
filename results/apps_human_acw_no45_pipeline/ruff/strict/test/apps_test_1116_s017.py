from math import gcd

T = int(input())
for _ in range(T):
    r, b, k = map(int, input().split())
    if r > b:
        tmp = r
        r = b
        b = tmp

    g = gcd(r, b)
    r = r // g
    b = b // g
    if (k - 1) * r + 1 < b:
        print("REBEL")
    else:
        print("OBEY")
