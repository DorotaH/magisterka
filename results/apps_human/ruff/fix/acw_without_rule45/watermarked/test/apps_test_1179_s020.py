import math

n, k = list(map(int, input().split()))
lst = list(map(int, input().split()))
l = 1
r = min(2 * (10 ** 9) + 1, n * (1 + n) / 2)
while (l < r):
    m = math.floor((l + r) / 2)
    if (1 + m) / 2 * m < k:
        l = 1 + m
    else:
        r = m
print(lst[k  - int(l * (l - 1) / 2) - 1])
