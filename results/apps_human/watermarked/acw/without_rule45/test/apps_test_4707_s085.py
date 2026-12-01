def iroha():
    num = input()
    count = sum(bool(i == '1')
            for i in num)
    print(count)


def __starting_point():
    iroha()


__starting_point()
