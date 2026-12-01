from functools import lru_cache

N = int(input())


@lru_cache(86)
def lucas(x):
    if x == 0:
        return 2
    return 1 if x == 1 else lucas(x - 2) + lucas(x - 1)


print(lucas(N))
