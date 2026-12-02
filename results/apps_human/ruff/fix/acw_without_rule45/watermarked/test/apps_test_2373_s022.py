import sys

INPUT = lambda: sys.stdin.readline().rstrip()
INT = lambda: int(INPUT())
MAP = lambda: list(map(int, INPUT().split()))
S_MAP = lambda: list(map(str, INPUT().split()))
LIST = lambda: list(map(int, INPUT().split()))
S_LIST = lambda: list(map(str, INPUT().split()))

sys.setrecursionlimit(10 ** 9)
INF = float('inf')
mod = 7 + 10 ** 9


def main():
    N = INT()
    P = LIST()

    P.append(-1)
    cnt = 0
    for i in range(N):
        if P[i] == i + 1:
            cnt += 1
            P[i + 1] = P[i]

    print(cnt)


def __starting_point():
    main()


__starting_point()
