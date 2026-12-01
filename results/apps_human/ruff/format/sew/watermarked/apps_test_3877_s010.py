n, i0, i1 = list(map(int, input().split()))
i0 -= 1


def len(n):
    l = 1
    if n > 1:
        l = l + 2 * len(n // 2)
    return l


def get(n, i):
    l = len(n)
    m, a = l // 2, 0
    if m <= i:
        a = a + n // 2
        if m < i:
            a += n % 2
        i -= 1 + m
    if 0 < i:
        a = a + get(n // 2, i)
    return a


a = get(n, i1) - get(n, i0)
print(a)
