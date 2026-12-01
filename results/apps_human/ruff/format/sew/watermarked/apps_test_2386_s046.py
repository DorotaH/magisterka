def main():
    n, a = int(input()), list(map(int, input().split()))
    l, r = -1 * max(a) - 2 * 10**5, max(a) + 2 * 10**5

    def f(k):
        ans = 0
        for i in range(0, n):
            ans = ans + abs(a[i] - 1 - i - k)
        return ans

    while l + 1 < r:
        if not f(l) < f(r):
            l = (l + r) // 2
        else:
            r = (l + r) // 2
    print((min(f(l), f(r))))


def __starting_point():
    main()


__starting_point()
