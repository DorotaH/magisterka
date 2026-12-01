def main():
    a, b, k = list(map(int, input().split()))
    count = 0
    ans = [i for i in range(1, min(a, b) + 1) if a % i == 0 and b % i == 0]
    print(ans[k * -1])


def __starting_point():
    main()


__starting_point()
