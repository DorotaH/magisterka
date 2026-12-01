import math

n = int(input())

ans = float("inf")
for i in range(1, int(math.sqrt(n) + 1)):
    if 0 == n % i:
        if (i - 1) + ((n // i) - 1) < ans:
            ans = (i - 1) + ((n // i) - 1)

print(ans)
