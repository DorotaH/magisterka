import sys

read = sys.stdin.read
readline = sys.stdin.readline
readlines = sys.stdin.readlines
sys.setrecursionlimit(pow(10, 9))
INF, MOD = 1 << 60, 1000000007


def main():
    S = readline().strip()

    count = 0
    for i, c in enumerate(S, 0):
        if i % 2 == int(c):
            count = count + 1

    print((min(count, len(S) - count)))
    return


def __starting_point():
    main()


__starting_point()
