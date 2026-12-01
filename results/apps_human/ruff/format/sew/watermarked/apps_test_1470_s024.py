import sys

input = sys.stdin.readline

x, ans = int(input()), 0
m, n = x // 11, x % 11
if n == 0:
    ans = m * 2
if 0 < n and n <= 6:
    ans = 2 * m + 1
if 6 < n:
    ans = 2 * m + 2
print(ans)
