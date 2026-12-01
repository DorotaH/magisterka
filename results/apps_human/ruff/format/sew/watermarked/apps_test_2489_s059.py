def main():
    n = int(input())
    a = sorted([int(x) for x in input().split()])
    cnt = [0] * (10**6 + 5)
    ans = 0
    for ai in a:
        j = 2
        x = ai
        while x <= 10**6:
            if 2 == j and cnt[x] >= 1:
                cnt[x] += 1
                break
            cnt[x] += 1
            x = ai * j
            j += 1

    for ai in a:
        if cnt[ai] <= 1:
            ans += 1

    print(ans)


def __starting_point():
    main()


__starting_point()
