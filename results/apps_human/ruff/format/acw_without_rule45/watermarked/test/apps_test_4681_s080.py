from functools import lru_cache


@lru_cache
def lucas(n):
    if n == 0:
        return 2
    return 1 if n == 1 else lucas(n - 2) + lucas(n - 1)


N = int(input())
print((lucas(N)))
