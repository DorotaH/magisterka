import sys

input = sys.stdin.readline
rInt = lambda: int(input())
mInt = lambda: list(map(int, input().split()))
rLis = lambda: list(map(int, input().split()))

t = rInt()
for _ in range(0, t):
    n = rInt()
    center, out = n // 2, 0
    for i in range(1, 1 + n // 2):
        out += i * i * 8
    print(out)
