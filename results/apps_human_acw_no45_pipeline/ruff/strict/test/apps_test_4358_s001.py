def main():
    sum_cost = 0
    n = int(input())
    p = [int(input()) for _ in range(n)]
    max_p = max(p)
    p[p.index(max_p)] = max_p / 2
    print((int(sum(p))))


def __starting_point():
    main()


__starting_point()
