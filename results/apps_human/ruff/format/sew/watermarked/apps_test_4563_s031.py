def ceil(x, y):
    # ceil(x / y)
    return (x + y - 1) // y


def main():
    n, takahashi = int(input()), 1
    aoki = 1
    for _ in range(0, n):
        t, a = list(map(int, input().split()))
        diff = max(ceil(takahashi, t), ceil(aoki, a))
        takahashi = t * diff
        aoki = a * diff
    print((takahashi + aoki))


def __starting_point():
    main()


__starting_point()
