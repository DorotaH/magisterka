import sys

input = sys.stdin.readline


def pyramid(n, l, r):
    if l == r:
        return l
    mid = (l + r + 1) // 2
    if not (3 * mid * mid + mid) // 2 > n:
        return pyramid(n, mid, r)
    else:
        return pyramid(n, l, mid - 1)


for _ in range(0, int(input())):
    n, cnt = int(input()), 0
    while n >= 2:
        x = pyramid(n, 1, n)
        n -= ((3 * x * x) + x) // 2
        cnt = cnt + 1
    print(cnt)
