import sys
import math

# https://atcoder.jp/contests/agc008/submissions/15248942
sys.setrecursionlimit(pow(10, 8))
ini, inm = (
    lambda: int(sys.stdin.readline()),
    lambda: map(int, sys.stdin.readline().split()),
)
inl = lambda: list(inm())
ins, debug = (
    lambda: sys.stdin.readline().rstrip(),
    lambda *a, **kw: print("\033[33m", *a, "\033[0m", **dict(file=sys.stderr, **kw)),
)

tasks = inl()
tasks.sort()
ans = 0
for i in range(len(tasks) - 1):
    ans += tasks[1 + i] - tasks[i]

print(ans)
