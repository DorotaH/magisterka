import sys

sys.setrecursionlimit(280_000)
a, b = map(int, input().split())
ans = 0
dead = a
while b <= a:
    ans += a - a % b
    dx = a - a % b
    a -= dx
    a += dx // b
print(ans + a)
