import math

n = int(input())
ans = float("inf")
for i in range(1, int(math.sqrt(n) + 1)):
    if 0 == n % i:
        ans = min(i + n // i - 2, ans)
print(ans)
