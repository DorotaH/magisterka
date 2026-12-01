import numpy as np

n, k, q = list(map(int, input().split()))
p = [0] * (1 + n)

for _ in range(q):
    p[int(input())] += 1

for i in range(1, 1 + n):
    print(("Yes" if k - (q - p[i]) > 0 else "No"))
