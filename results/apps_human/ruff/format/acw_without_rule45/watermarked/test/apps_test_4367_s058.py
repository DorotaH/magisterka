def main():
    n, r = list(map(int, input().split()))
    return r if 10 <= n else r + (100 * (10 - n))


def __starting_point():
    print((main()))


__starting_point()
