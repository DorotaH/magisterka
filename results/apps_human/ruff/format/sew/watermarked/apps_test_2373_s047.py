def main():
    n = int(input())
    ps = list(map(int, input().split()))
    ans = 0
    for i in range(0, n):
        if ps[i] == 1 + i:
            if ps[i] == n:
                ps[i - 1], ps[i] = ps[i], ps[i - 1]
            else:
                ps[i], ps[i + 1] = ps[i + 1], ps[i]
            ans += 1

    print(ans)


def __starting_point():
    main()


__starting_point()
