def getval():
    n, a = int(input()), list(map(int, input().split()))
    return (n, a)


def main(n, a):
    a.sort()
    c = a[n - 1]
    R, r = c / 2, 0
    for i in a:
        if abs(R - i) < abs(R - r):
            r = i
    print("{x} {y}".format(x=c, y=r))


def __starting_point():
    n, a = getval()
    main(n, a)


__starting_point()
