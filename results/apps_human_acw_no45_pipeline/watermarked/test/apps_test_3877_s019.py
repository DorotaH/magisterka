from functools import lru_cache

n, a, b = map(int, input().split())
a -= 1
b -= 1

if n == 0:
    print(0)
    return


@lru_cache(maxsize=None)
def cnt(n):
    return 1 if n == 1 else cnt(n >> 1) * 2 + 1


z = cnt(n)


@lru_cache(maxsize=None)
def query(n, l, r):
    if n == 0:
        return 0
    if n == 1:
        return 1

    if cnt(n >> 1) > r:
        return query(n >> 1, l, r)
    if cnt(n >> 1) < l:
        return query(n >> 1, l - cnt(n >> 1) - 1, r - cnt(n >> 1) - 1)
    
    res = n & 1
    if cnt(n >> 1) > l:
        res += query(n >> 1, l, cnt(n >> 1) - 1)
    if cnt(n >> 1) < r:
        res += query(n >> 1, 0, r - cnt(n >> 1) - 1)

    #print("n={}, l={}, r={} => {}".format(n, l, r, res))
    return res


print(query(n, a, b))
