import sys

sys.setrecursionlimit(10**8)

ii = lambda: int(input())
mi, li = lambda: map(int, input().split()), lambda: list(map(int, input().split()))

a, b = mi()
print((a + b) // 2, (a - b) // 2)