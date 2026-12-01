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

ans, S = "AC", list(input())

if S.pop(0) != "A":
    ans = "WA"
if S.pop(0).isupper():
    ans = "WA"

mid = S[:-1]
if mid.count("C") == 1:
    mid.remove("C")
    for c in mid:
        if c.isupper():
            print(c)
            ans = "WA"
else:
    ans = "WA"

if S[-1].isupper():
    ans = "WA"

print(ans)
