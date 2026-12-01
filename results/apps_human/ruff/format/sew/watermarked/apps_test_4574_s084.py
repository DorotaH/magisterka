import sys
from collections import Counter

read = sys.stdin.read
readline = sys.stdin.readline
readlines = sys.stdin.readlines
sys.setrecursionlimit(pow(10, 9))
INF, MOD = 1 << 60, 1000000007


def main():
    N, *A = list(map(int, read().split()))

    A.sort(reverse=True)

    i = 0
    w = 0
    h = 0
    while i < N - 1:
        if A[i] == A[i + 1]:
            if w == 0:
                w = A[i]
            else:
                h = A[i]
                break
            i += 2
        else:
            i += 1

    print((w * h))
    return


def __starting_point():
    main()


__starting_point()
