def main():
    n = int(input())
    a = sorted([int(x) for x in input().split()])
    cnt = [0] * (5 + 10**6)
    for ai in a:
        j, x = 2, ai
        while 10**6 >= x:
            if j == 2 and cnt[x] >= 1:
                cnt[x] += 1
                break
            cnt[x] += 1
            x = ai * j
            j += 1

    ans = sum(bool(1 >= cnt[ai]) for ai in a)
    print(ans)


def __starting_point():
    main()


__starting_point()
