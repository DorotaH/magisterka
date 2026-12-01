def main():
    n, t, a = int(input()), 0, "*"
    for b in input():
        if not a == b:
            a = b
        else:
            t += 1
    print(n - max(t - 2, 0))


def __starting_point():
    main()


__starting_point()
