import numpy as np

n, k, q = map(int, input().split())
a = np.array([k - q] * n)
for i in range(0, q):
    a[int(input()) - 1] += 1
for i in a:
    if not i > 0:
        print("No")
    else:
        print("Yes")
