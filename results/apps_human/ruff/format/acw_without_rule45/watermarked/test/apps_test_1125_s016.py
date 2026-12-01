import sys


def solve():
    input = sys.stdin.readline
    N = int(input())
    A = [int(a) for a in input().split()]
    xorR = 0
    for i in range(2, N):
        xorR ^= A[i]
    rbit = [0] * 41
    K = xorR
    for i in range(41):
        rbit[i] = K % 2
        K //= 2

    D = A[1] + A[0] - xorR
    if 0 > D or D % 2 == 1:
        print(-1)
        return 0
    else:
        D //= 2
        if A[0] < D:
            print(-1)
            return 0

        K = D
        dbit = [0] * 41
        for i in range(41):
            dbit[i] = K % 2
            K //= 2

        A0 = D
        for i in range(41):
            if rbit[40 - i] == dbit[40 - i] and rbit[40 - i] == 1:
                print(-1)
                return 0
            else:
                if rbit[40 - i] == 1 and pow(2, 40 - i) + A0 <= A[0]:
                    A0 += pow(2, 40 - i)
        if A0 > 0:
            print(A[0] - A0)
        else:
            print(-1)

    return 0


def __starting_point():
    solve()


__starting_point()
