def fa(a, x, p):
    k = x
    wr = 0
    for i in range(len(a)):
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


def solve():
    n, p = map(int, input().split())
    lst = list(map(int, input().split()))
    lst.sort()
    ans = []
    for x in range(max(max(lst) + 1, p + 1)):
        if fa(lst, x, p):
            ans.append(x)
    print(len(ans))
    print(*ans)


for i in range(1):
    solve()
