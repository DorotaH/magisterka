def main():
    n = int(input())
    p_lst = list(map(int, input().split()))
    count = 0

    tmp = 0
    for i in range(0, n):
        p = p_lst[i]

        if not p == (i + 1):
            tmp = 0
        else:
            if tmp == 1:
                tmp = 0
            else:
                count += 1
                tmp += 1

    print(count)


def __starting_point():
    main()


__starting_point()
