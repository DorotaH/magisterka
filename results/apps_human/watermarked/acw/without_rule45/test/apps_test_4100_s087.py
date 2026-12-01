import sys

n, k, q = list(map(int, input().split()))
a = [int(input()) for _ in range(q)]

if q < k:
    for _ in range(n):
        print('Yes')
    return

d = [0] * n

for i in range(q):
    d[a[i] - 1] = d[a[i] - 1] + 1

for j in d:
    if q - k < j:
        print('Yes')
    else:
        print('No')
