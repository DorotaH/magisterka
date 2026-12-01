import math

N = int(input())

n = int(math.ceil(math.sqrt(N)))

ans = int(1e18)
for i in range(1, 1 + n):
    j = N // i
    if N % i == 0:
        ans = min(ans, i + j - 2)
print(ans)
