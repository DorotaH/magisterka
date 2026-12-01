N, S = map(int, input().split())
A = list(map(int, input().split()))
import numpy as np

d = np.zeros((N + 1, S + 1), dtype=np.int64)
d[0, 0] = 1
m = 998_244_353
for i in range(N):
    d[1 + i] = 2 * d[i] % m
    d[1 + i, A[i] :] = (d[1 + i, A[i] :] + d[i, : -A[i]]) % m
print(d[-1, -1])
