N = int(input())
import math

K = math.sqrt(N)
K = round(K)
for _ in range(K):
    L = N // K
    if N == K * L:
        break
    else:
        K -= 1
ans = K + L
ans -= 2
print(ans)
