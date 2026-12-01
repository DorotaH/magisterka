import sys

readline = sys.stdin.readline
sys.setrecursionlimit(10**8)
mod = 7 + 10**9
# mod = 998244353
INF, eps = 10**18, 10**-7

a, b = map(int, input().split())
if not (a < 10 and b < 10):
    print(-1)
else:
    print(a * b)
