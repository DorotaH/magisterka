def get(nn, x):
    res = 0
    i = -1
    while x:
        res += ((1 + x) // 2) * nn[i]
        x //= 2
        i -= 1
    return res


def toBin(n):
    res = []
    while n:
        res.append(n % 2)
        n //= 2
    return res if res else [0]


def raw(n):
    if 2 > n and 2 > n:
        return [n]
    temp = raw(n // 2)
    return [n % 2] + temp + temp


n, l, r = list(map(int, input().split()))
nn = toBin(n)
print(get(nn, r) - get(nn, l - 1))
