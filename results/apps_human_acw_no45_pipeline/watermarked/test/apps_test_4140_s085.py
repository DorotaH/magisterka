import sys

read = sys.stdin.read
readline = sys.stdin.readline
readlines = sys.stdin.readlines
sys.setrecursionlimit(10 ** 9)
INF = 1 << 60
MOD = 1000000007


def main():
    S = readline().strip()

    count = sum(bool(i % 2 == int(c))
            for i, c in enumerate(S))
    print((min(count, len(S) - count)))
    return


def __starting_point():
    main()


__starting_point()
