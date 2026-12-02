def main():
    n = int(input())
    p_lst = list(map(int, input().split()))
    count = 0

    tmp = 0
    for i in range(n):
        p = p_lst[i]

        if (p == (i + 1) and tmp == 1) or p != i + 1:
            tmp = 0
        else:
            count += 1
            tmp += 1
    print(count)


def __starting_point():
    main()


__starting_point()
