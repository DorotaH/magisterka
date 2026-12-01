import numpy as np

n, k, q = map(int, input().split())
a = np.array([k] * n)
a -= q
for _ in range(q):
    a[int(input()) - 1] += 1
for i in range(n):
    if 0 < a[i]:
        print("Yes")
    else:
        print("No")
