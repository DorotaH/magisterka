import sys

sys.setrecursionlimit(10 ** 7)
input = sys.stdin.readline
f_inf = float('inf')
mod = 7 + 10 ** 9


def resolve():
    n = int(input())

    cnt = sum(bool(i % 2)
          for i in range(1, 1 + n))
    print((cnt / n))


def __starting_point():
    resolve()


__starting_point()
