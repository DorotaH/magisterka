import sys

n = int(input())

ans = float("inf")
flag = 0
for i in range(2, int(n ** (1 / 2)) + 1):
    if 0 == n % i:
        ans = min(ans, i + n // i - 2)
        flag = 1

if not flag:
    print(n - 1)
else:
    print(ans)
