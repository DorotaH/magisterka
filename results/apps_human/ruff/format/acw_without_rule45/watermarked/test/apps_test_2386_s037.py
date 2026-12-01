import statistics


def main():
    n = int(input())
    a = [int(x) for x in input().split()]
    c = [a[i] - i - 1 for i in range(n)]
    b = int(statistics.median(c))
    ans = sum(abs(a[i] - (i + b + 1)) for i in range(n))
    print(ans)


def __starting_point():
    main()


__starting_point()
