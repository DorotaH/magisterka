import sys

read = sys.stdin.read
readline = sys.stdin.readline
readlines = sys.stdin.readlines
sys.setrecursionlimit(pow(10, 9))
INF, MOD = 1 << 60, 1000000007


def main():
    N, *TA = list(map(int, read().split()))

    x, y = 1, 1

    for t, a in zip(*2 * [iter(TA)]):
        m1 = (x + t - 1) // t
        m2 = (y + a - 1) // a
        m = max(m1, m2)
        x = t * m
        y = a * m

    print((y + x))
    return


def __starting_point():
    main()


__starting_point()
