def __starting_point():

    N, K, Q = map(int, input().split())
    A = [0] * N

    for _ in range(Q):
        n = int(input())
        A[n - 1] += 1

    for x in A:
        if 0 < K - (Q - x):
            print("Yes")
        else:
            print("No")


__starting_point()
