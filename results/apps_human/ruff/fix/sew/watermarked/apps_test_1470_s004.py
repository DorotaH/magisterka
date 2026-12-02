import sys

input = sys.stdin.readline
sys.setrecursionlimit(10 ** 7)

x = int(input())

ans = 0
q, r = x // 11, x % 11

ans += 2 * q
if  r == 0:
    pass
elif  r<=6:
    ans = ans + 1
else:
    ans = ans + 2

print(ans)