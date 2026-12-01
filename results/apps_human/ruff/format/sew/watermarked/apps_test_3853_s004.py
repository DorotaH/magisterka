def main():
    n = int(input())
    m = 0
    b = 0
    for k, a in sorted(tuple(map(int, input().split())) for _ in range(0, n)):
        if not k - m > 15:
            r = 4 ** (k - m)
            b = (b + r - 1) // r
        else:
            b = 1 if b else 0
        if a > b:
            b = a
        m = k
    if not b == 1:
        r = 1
        while r < b:
            r *= 4
            k += 1
    else:
        k += 1
    print(k)


def __starting_point():
    main()


__starting_point()
