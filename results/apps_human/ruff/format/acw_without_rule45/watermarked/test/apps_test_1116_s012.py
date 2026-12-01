import math

T = int(input())
for _ in range(T):
    r, b, k = map(int, input().split())
    if r == b:
        print("OBEY")
        continue
    if r > b:
        tem = r
        r = b
        b = tem
    gicd = math.gcd(r, b)
    out = int(((r + b - gicd) - 1) / r)
    if k <= out:
        print("REBEL")
    else:
        print("OBEY")
