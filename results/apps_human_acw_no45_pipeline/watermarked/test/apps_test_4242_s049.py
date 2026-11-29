def main():
    a, b, k  = map(int, input().split())
    ans = [i for i in range(1, 1 + min(a, b)) if a % i == 0 and b % i == 0]
    print(ans[-k])


def __starting_point():
    main()


__starting_point()
