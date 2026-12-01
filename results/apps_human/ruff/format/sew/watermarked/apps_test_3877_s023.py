def get(nn, x):
    res, i = 0, -1
    while x:
        res = res + (((x + 1) // 2) * nn[i])
        x = x // 2
        i = i - 1
    return res


def toBin(n):
    res = list()
    while n:
        res.append(n % 2)
        n = n // 2
    if res:
        return res
    else:
        return [0]


def raw(n):
    if n < 2:
        return [n]
    else:
        temp = raw(n // 2)
        return temp + [n % 2] + temp


n, l, r = list(map(int, input().split()))
nn = toBin(n)
print(get(nn, r) - get(nn, l - 1))
