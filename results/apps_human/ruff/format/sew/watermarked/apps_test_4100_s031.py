import numpy as np

n, k, q = map(int, input().split())
p = np.full(n, k, dtype=np.int)
first = 0
for i in range(0, q):
    a = int(input())
    p -= 1
    p[a - 1] += 1
for i in p:
    if not i <= 0:
        print("Yes")
    else:
        print("No")
