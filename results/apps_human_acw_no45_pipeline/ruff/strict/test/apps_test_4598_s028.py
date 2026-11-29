def iroha():
    count = int(input())
    result = sum(i for i in range(count + 1))
    print(result)


def __starting_point():
    iroha()


__starting_point()
