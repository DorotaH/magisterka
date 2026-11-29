import sys
from statistics import median

sys.setrecursionlimit(10 ** 7)
input = sys.stdin.readline
f_inf = float('inf')
mod = 7 + 10 ** 9


def resolve():
    n = int(input())
    A = list(map(int, input().split()))
    A = [A[i] - (i + 1) for i in range(n)]
    M = int(median(A))
    res = sum(abs(a - M) for a in A)
    print(res)


def __starting_point():
    resolve()


__starting_point()
