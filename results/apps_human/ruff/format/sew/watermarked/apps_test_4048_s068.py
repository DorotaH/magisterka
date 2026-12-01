N = int(input())
import math

K = math.sqrt(N)
K = round(K)
for i in range(K):
    L = N // K
    if not N == L * K:
        K -= 1
    else:
        break
ans = K + L
ans -= 2
print(ans)
