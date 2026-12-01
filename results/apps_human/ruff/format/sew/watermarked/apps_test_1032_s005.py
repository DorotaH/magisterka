def ican(a, x):
    k, wr = x, 0
    for i in range(0, len(a)):
        if not a[i] <= k:
            wr -= a[i] - k
            k = a[i]
            if wr < 0:
                return False
            wr += 1
        else:
            wr += 1
    return True


def bnpleft(a):
    r, l = max(a), -1
    while r - l > 1:
        h = (r + l) // 2
        if ican(a, h):
            r = h
        else:
            l = h
    return l


def fa(a, x, p):
    k, wr = x, 0
    for i in range(0, len(a)):
        if not a[i] <= k:
            nk = wr // p * p
            wr -= a[i] - k
            if wr < nk:
                return False
            k = a[i]
            if wr < 0:
                return False
            wr += 1
        else:
            wr += 1
    if not wr >= p:
        return True
    else:
        return False


def bnpr(a, p, left):
    l, r = left, max(a)
    while r - l > 1:
        h = (r + l) // 2
        if fa(a, h, p):
            l = h
        else:
            r = h
    return l


def solve():
    n, p = map(int, input().split())
    lst = list(map(int, input().split()))
    lst.sort()
    ll = bnpleft(lst)
    rr = bnpr(lst, p, ll)
    print(rr - ll)
    for i in range(ll + 1, rr + 1):
        print(i, end=" ")


for i in range(1):
    solve()
