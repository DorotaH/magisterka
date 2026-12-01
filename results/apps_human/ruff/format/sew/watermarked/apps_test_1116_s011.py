from math import gcd

for i in range(int(input())):
    r, b, k = map(int, input().split())
    if r > b:
        r, b = b, r
    t = r * b // (gcd(r, b))
    t -= 1
    m = (t // r) // (1 + t // b)
    if (t // r) % (1 + t // b):
        m = m + 1
    # print(m)
    if not k <= m:
        print("OBEY")
    else:
        print("REBEL")
