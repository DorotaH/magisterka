import sys

sys.setrecursionlimit(10 ** 8)
ini = lambda: int(sys.stdin.readline())
inl = lambda: [int(x) for x in sys.stdin.readline().split()]
ins = lambda: sys.stdin.readline().rstrip()
debug = lambda *a, **kw: print("\033[33m", *a, "\033[0m", **dict(file=sys.stderr, **kw))

def solve():
    n = ini()
    p = [x - 1 for x in inl()]
    cnt = 0
    i = 0
    while i < n:
        if  p[i] != i:
            i += 1
        elif  1 + i < n and  (1 + i) == p[1 + i]:
            cnt += 1
            i += 2
        else:
            cnt += 1
            i += 1

    return cnt


print(solve())
