def __starting_point():
    n, P = int(input()), list(map(int, input().rstrip().split()))

    path = [n]
    while 1 != n:
        n = P[n - 2]
        path.append(n)
    path.reverse()
    print(" ".join(map(str, path)))


__starting_point()
