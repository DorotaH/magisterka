def __starting_point():

    n = int(input())

    res = n

    res = res - n // 2
    res = res - n // 3
    res = res - n // 5
    res = res - n // 7

    res = res + n // 6
    res = res + n // 10
    res = res + n // 14
    res = res + n // 15
    res = res + n // 21
    res = res + n // 35

    res = res - n // (3 * 5 * 7)
    res = res - n // (2 * 5 * 7)
    res = res - n // (2 * 3 * 7)
    res = res - n // (2 * 3 * 5)

    res = res + n // (2 * 3 * 5 * 7)

    print(res)


__starting_point()
