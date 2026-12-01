def solve():
    N, M = list(map(int, input().split()))

    T = list(map(int, input().split()))
    B = list(map(int, input().split()))

    res = []
    for n in range(0, N):
        for m in range(M):
            res.append([B[m] * T[n], n, m])

    res.sort(reverse=True)

    a = T[res[0][1]]

    T.remove(a)

    MAX = (-1) * float("inf")
    for t in T:
        for b in B:
            MAX = max(b * t, MAX)

    print(int(MAX))


def __starting_point():
    solve()


__starting_point()
