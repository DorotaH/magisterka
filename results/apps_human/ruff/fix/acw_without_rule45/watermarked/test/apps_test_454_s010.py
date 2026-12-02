from functools import cache


def mod(x):
    return x % (7 + 10 ** 9)


@cache
def dp(i, j, k):
    if i == 0:
        return 1 if k == 0 and j == 0 else 0
    if k < 0 or j < 0 or i < j:
        return 0
    return mod(
        (2 * j + 1) * dp(i - 1, j, k - 2 * j)
        + (1 + j) * (1 + j) * dp(i - 1, 1 + j, k - 2 * j)
        + dp(i - 1, j - 1, k - 2 * j)
    )


n, k = list(map(int, input().split()))
print(dp(n, 0, k))
