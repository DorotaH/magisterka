import sys

x = int(sys.stdin.readline())
n, r = x // 11, x % 11
if r == 0:
    print(n * 2)
elif r <= 6:
    print(1 + 2 * n)
else:
    print(2 * (n + 1))
