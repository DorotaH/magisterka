n, i0, i1 = list(map(int, input().split()))
i0 -= 1


def len(n):
    l = 1
    if 1 < n:
        l += 2 * len(n // 2)
    return l


def get(n, i):
    l = len(n)
    m = l // 2
    a = 0
    if i >= m:
        a += n // 2
        if i > m:
            a += n % 2
        i -= 1 + m
    if i > 0:
        a += get(n // 2, i)
    return a


a = get(n, i1) - get(n, i0)
print(a)
