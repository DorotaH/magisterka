3

from functools import cache


@cache
def length(n):
    return 1 if n <= 1 else 2 * length(n // 2) + 1


@cache
def solve(n, l, r):
    if l > r:
        return 0
    if n <= 1:
        assert l == r and l == 1
        return n
    mid = 1 + length(n // 2)
    if mid > r:
        return solve(n // 2, l, r)
    if l > mid:
        return solve(n // 2, l - mid, r - mid)
    return (n % 2) + solve(n // 2, l, mid - 1) + solve(n // 2, 1, r - mid)


n, l, r = list(map(int, input().split()))
print(solve(n, l, r))
