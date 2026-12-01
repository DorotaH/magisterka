def iroha():
    a, b = list(map(int, input().split()))

    num = a + b
    if 24 <= num:
        new_num = num % 24
        print(new_num)
    else:
        print(num)


def __starting_point():
    iroha()


__starting_point()
