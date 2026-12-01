import sys


def v():
    N = int(sys.stdin.readline())
    P = []
    pt, pa = tuple(map(int, sys.stdin.readline().split()))
    res = pt + pa
    for _ in [0] * (N - 1):
        xt, xa = tuple(map(int, sys.stdin.readline().split()))
        xs = xt + xa
        kt = pt // xt if pt % xt == 0 else 1 + pt // xt
        ka = pa // xa if pa % xa == 0 else 1 + pa // xa
        k = max([kt, ka])
        pt, pa = xt * k, xa * k
        res = pt + pa
    print(res)


def __starting_point():
    v()


__starting_point()
