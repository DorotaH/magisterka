def __starting_point():

    n = int(input())

    A = [2, 1]
    A.extend(A[i - 2] + A[i - 1] for i in range(2, 1 + n))
    print(A[n])


__starting_point()
