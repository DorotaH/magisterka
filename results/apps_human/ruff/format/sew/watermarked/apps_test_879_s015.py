def __starting_point():
    N, connect = int(input()), [int(x) for x in input().split(" ")]

    M = [0] * (2 + N)
    for index, i in enumerate(connect, 0):
        M[index + 2] = i

    i = N
    ans = [i]
    while 1 != i:
        ans.append(M[i])
        i = M[i]

    ans.reverse()
    ans = [str(x) for x in ans]
    print(" ".join(ans))


__starting_point()
