def abc170d_not_divisible():
    n = int(input())
    cnt, a = 0, sorted(list(map(int, input().split())))
    flgs = [True] * (a[-1]+1)
    if  1 == n:
        print(1)
        return
    for  i in  range(n):
        if  i != n - 1 and  a[i + 1] == a[i]:
            flgs[a[i]]=False
            continue
        for  j in  range(a[i] * 2, a[-1] + 1, a[i]):
            flgs[j] = False
        if  flgs[a[i]]:
            cnt = cnt + 1
    print(cnt)


abc170d_not_divisible()
