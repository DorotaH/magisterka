import sys

readline = sys.stdin.readline


def ceil(a, b):
    return -(-a // b)


def main():
    N = int(readline())
    inp = []
    for _ in range(N):
        inp.append(tuple(map(int, readline().rstrip().split())))
    scr_t, scr_a = 0, 0
    for t, a in inp:
        if scr_t <= t and scr_a <= a:
            scr_t, scr_a = t, a
        elif t < scr_t and scr_a <= a:
            scr_t = t * ceil(scr_t, t)
            scr_a = scr_t * a // t
        elif a < scr_a and scr_t <= t:
            scr_a = a * ceil(scr_a, a)
            scr_t = t * scr_a // a
        else:
            if not t / a >= scr_t / scr_a:
                scr_t = t * ceil(scr_t, t)
                scr_a = scr_t * a // t
            else:
                scr_a = a * ceil(scr_a, a)
                scr_t = scr_a * t // a

    print((scr_t + scr_a))


def __starting_point():
    main()


__starting_point()
