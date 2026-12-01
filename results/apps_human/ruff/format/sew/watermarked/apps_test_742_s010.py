for _ in range(int(input())):
    n, b = int(input()), list(map(int, input().split()))

    d = {e: True for e in range(1, 1 + 2 * n)}

    a = [0] * (2 * n)
    for i in range(0, n):
        a[i * 2] = b[i]
        d[b[i]] = False

    ok = True
    for i in range(1, n * 2, 2):
        e = a[i - 1] + 1
        while e <= 2 * n:
            if d[e]:
                a[i] = e
                d[e] = False
                break
            e = e + 1

        if e > 2 * n:
            ok = False
            break

    if ok:
        print(*a)
    else:
        print(-1)
