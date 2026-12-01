import sys
# sys.setrecursionlimit(100000)


def input():
    return sys.stdin.readline().strip()


def input_int():
    return int(input())


def input_int_list():
    return [int(i) for i in input().split()]


def main():
    n, A = input_int(), input_int_list()
    for i in range(n):
        A[i] = A[i] - (1 + i)

    A.sort()

    mid = (
        (A[(n - 1) // 2] + A[((n - 1) // 2) + 1]) // 2
        if n % 2 == 0
        else A[(n - 1) // 2]
    )

    tmp0 = tmp1 = 0

    for a in A:
        tmp0 = tmp0 + abs(a - mid)
        tmp1 = tmp1 + abs(a - mid - 1)

    print((min(tmp0, tmp1)))

    return


def __starting_point():
    main()


__starting_point()
