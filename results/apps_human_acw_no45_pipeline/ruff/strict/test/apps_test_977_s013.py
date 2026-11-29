def fa(a, x, p):
    k = x
    wr = 0
    for i in range(len(a)):
        if k < a[i]:
            nk = wr // p * p
            wr -= a[i] - k
            if nk > wr:
                return False
            k = a[i]
            if wr < 0:
                return False
        wr += 1
    return bool(wr < p)


def solve():
    n, p = map(int, input().split())
    lst = list(map(int, input().split()))
    lst.sort()
    ans = [x for x in range(max(1 + max(lst), 1 + p)) if fa(lst, x, p)]
    print(len(ans))
    print(*ans)


for _ in range(1):
    solve()
