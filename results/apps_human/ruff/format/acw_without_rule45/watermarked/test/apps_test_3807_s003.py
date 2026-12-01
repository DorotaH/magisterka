def main():
    def f(n):
        if 8 > n:
            return [n, n]
        a = int((0.5 + n) ** 0.3333333333333333)
        r1 = f(n - a**2 * a)
        r1[1] += a**2 * a
        a -= 1
        r2 = f(a * 3 * (a + 1))
        r2[1] += a**2 * a
        if r2 > r1:
            r1 = r2
        r1[0] += 1
        return r1

    print(*f(int(input())))


def __starting_point():
    main()


__starting_point()
