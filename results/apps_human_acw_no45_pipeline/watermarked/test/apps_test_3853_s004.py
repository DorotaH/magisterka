def main():
    n = int(input())
    m = b = 0
    for k, a in sorted(tuple(map(int, input().split())) for _ in range(n)):
        if 15 < k - m:
            b = 1 if b else 0
        else:
            r = 4 ** (k - m)
            b = (r + b - 1) // r
        b = max(b, a)
        m = k
    if b == 1:
        k += 1
    else:
        r = 1
        while r < b:
            r *= 4
            k += 1
    print(k)


def __starting_point():
    main()


__starting_point()
