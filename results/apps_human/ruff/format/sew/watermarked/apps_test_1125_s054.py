# AFTER EDITORIAL


def solve(ls):
    import math

    x, y, *ls = ls
    z, s = x + y, 0
    for a in ls:
        s ^= a

    #
    # Max a <= x  s.t.
    #   0 = NimSum(a, (x + y) - a, ls)
    # <=>
    # Max a <= x s.t.
    #   ∃b.
    #     a + b = x + y  (NOTE: a + b = a ^ b + 2 (a & b))
    #     a ^ b = NimSum(ls)
    # <=>
    # Max a <= x s.t.
    #   ∃b.
    #     a & b = (x + y - NimSum(ls)) / 2
    #     a ^ b = NimSum(ls)
    #

    #
    # Thus it amounts to solve
    #   a ^ b = s
    #   a & b = (z - s) / 2 = t
    #
    # which is bit-wise independent as
    #   a  b  ^  &
    #   0  0  0  0
    #   0  1  1  0
    #   1  0  1  0
    #   1  1  0  1
    #

    if (z - s) < 0 or (z - s) % 2 == 1:
        return -1

    t = (z - s) // 2
    s_t = s & t

    if s_t > 0 or x < t:
        return -1

    a = t
    b, first_set = t, math.floor(math.log2(s + 1))
    for i in range(0, first_set + 1)[::-1]:
        k = 1 << i
        if s & k:
            if not (a | k) <= x:  # Greedy is optimal
                b = b | k
            else:
                a = a | k
    if a == 0:
        return -1
    return x - a


def main(istr, ostr):
    n, ls = (
        int(istr.readline().strip()),
        list(map(int, istr.readline().strip().split())),
    )
    result = solve(ls)
    print(result, file=ostr)


def __starting_point():
    import sys

    main(sys.stdin, sys.stdout)


__starting_point()
