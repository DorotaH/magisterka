def main():
    N = int(input())
    TA = [list(map(int, input().split(' '))) for _ in range(N)]
    if N == 1:
        print(sum(TA[0]))
        return
    cur_t, cur_a = TA[0]
    for t, a in TA[1:]:
        ratio = max([(t + cur_t - 1) // t, (a + cur_a - 1) // a])
        cur_t, cur_a = t * ratio, a * ratio
    print(cur_a + cur_t)


def __starting_point():
    main()


__starting_point()
