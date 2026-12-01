import math

for _ in range(int(input())):
    n, k = list(map(int, input().split()))
    l, r = k // (n - 1), k % (n - 1)
    if 0 == r:
        r = -1
    print((l * n) + r)
