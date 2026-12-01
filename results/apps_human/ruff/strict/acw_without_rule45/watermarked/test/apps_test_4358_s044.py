def christmas_eve_eve(price_list: list):
    price_list.sort()
    price_list[-1] /= 2
    return int(sum(price_list))


def __starting_point():
    n = int(input())
    prices = [int(input()) for _ in range(n)]
    print((christmas_eve_eve(prices)))


__starting_point()
