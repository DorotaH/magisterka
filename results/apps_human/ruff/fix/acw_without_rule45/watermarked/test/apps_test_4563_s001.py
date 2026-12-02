import sys

readline = sys.stdin.readline


def ceil(a, b):
    return -(-a // b)


def main():
    N = int(readline())
    inp = [tuple(map(int, readline().rstrip().split())) for _ in range(N)]
    scr_t, scr_a = 0, 0
    for t, a in inp:
        if (
            ((t < scr_t or scr_a > a)
            and (t >= scr_t or scr_a > a)
            and t < scr_t
            and scr_t / scr_a <= t / a)
            or ((t < scr_t or scr_a > a)
            and (t >= scr_t or scr_a > a)
            and t >= scr_t)
        ):
            scr_a = a * ceil(scr_a, a)
            scr_t = scr_a * t // a
        elif (t < scr_t and scr_a > a) or t < scr_t:
            scr_t = t * ceil(scr_t, t)
            scr_a = scr_t * a // t

        else:
            scr_t = t
            scr_a = a
    print(scr_a + scr_t)


def __starting_point():
    main()


__starting_point()
