for  _ in  range(int(input())):
    n, b = int(input()), list(map(int, input().split()))

    d = dict.fromkeys(range(1, 1 + 2 * n), True)

    a = [0] * (2 * n)
    for  i in  range(n):
        a[i*2]=b[i]
        d[b[i]]=False

    ok = True
    for  i in  range(1, n*2, 2):
        e=a[i-1] + 1
        while  e <= 2*n:
            if d[e]:
                a[i] = e
                d[e] = False
                break
            e = e + 1

        if e > 2*n:
            ok = False
            break

    if ok:
        print(*a)
    else:
        print(-1)