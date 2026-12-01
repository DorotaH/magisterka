import sys


inint = lambda: int(sys.stdin.readline())
inintm = lambda: map(int, sys.stdin.readline().split())
inintl = lambda: list(inintm())
instrm = lambda: map(str, sys.stdin.readline().split())
instrl = lambda: list(instrm())

n = inint()
P = inintl()

ans = 0

for i in range(n - 1):
    a, b = P[i], P[i + 1]
    if a == 1 + i:
        P[i] = b
        P[1 + i] = a
        ans = ans + 1

if P[-1] == n:
    ans += 1

print(ans)
