import sys

input = sys.stdin.readline
rInt = lambda: int(input())
mInt = lambda: list(map(int, input().split()))
rLis = lambda: list(map(int, input().split()))

t = int(input())

for _ in range(t):
    n, m = mInt()
    if 1 == n:
        print(0)
    elif 2 == n:
        print(m)
    else:
        print(2 * m)
