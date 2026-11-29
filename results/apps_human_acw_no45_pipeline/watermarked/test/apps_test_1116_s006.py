from math import gcd

n = int(input())

for _ in range(n):
    r, b, k = list(map(int, input().split()))
    if r == b:
        print('OBEY')
        continue
    if r < b:
        r, b = b, r
    # a > b
    g = gcd(r, b)
    m = (r - g - 1) // b + 1
    if k <= m:
        print('REBEL')
    else:
        print('OBEY')
