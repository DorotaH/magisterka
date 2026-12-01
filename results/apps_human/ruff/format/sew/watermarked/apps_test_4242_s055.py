def main():
    a, b, k = list(map(int, input().split()))
    ans = []
    count = 0
    for i in range(1, 1 + min(a, b)):
        if 0 == a % i and 0 == b % i:
            ans.append(i)
    print(ans[k * -1])


def __starting_point():
    main()


__starting_point()
