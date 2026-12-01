import sys

sys.setrecursionlimit(pow(10, 8))
ini, inm = (
    lambda: int(sys.stdin.readline()),
    lambda: list(map(int, sys.stdin.readline().split())),
)
inl, ins = lambda: list(inm()), lambda: sys.stdin.readline().rstrip()
# debug = lambda *a, **kw: print(*a, **kw, file=sys.stderr)

s = ins()


def solve():
    lreq, odd = s[0] == s[-1], len(s) % 2 == 1
    return odd ^ lreq


print(("First" if solve() else "Second"))
